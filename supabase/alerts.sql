-- Has it been Breached? — email alerts for the watchlist.
-- Run schema.sql first. Then paste this whole file into Supabase → SQL Editor → New query, and click Run.
-- Safe to run more than once.

create extension if not exists pg_cron;
create extension if not exists pg_net;

-- 1. Each person's alert setting. No row means alerts are on (the default).
--    unsub_token lets the unsubscribe link in an email work without signing in.
create table if not exists public.alert_prefs (
  user_id      uuid        primary key references auth.users (id) on delete cascade,
  email_alerts boolean     not null default true,
  unsub_token  uuid        not null default gen_random_uuid() unique,
  updated_at   timestamptz not null default now()
);
alter table public.alert_prefs enable row level security;
revoke all on public.alert_prefs from anon, authenticated;

-- 2. What the alert job saw last time: how many breaches each company had.
--    Only the alert job (service_role) can read or change it.
create table if not exists public.alert_state (
  company_slug text        primary key,
  breach_count integer     not null,
  keys         text[]      not null default '{}',
  updated_at   timestamptz not null default now()
);
alter table public.alert_state enable row level security;
revoke all on public.alert_state from anon, authenticated;
grant select, insert, update, delete on public.alert_state to service_role;

-- 3. The dashboard reads and changes your own setting through these two functions.
create or replace function public.my_email_alerts() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((select email_alerts from public.alert_prefs where user_id = auth.uid()), true);
$$;

create or replace function public.set_email_alerts(p_on boolean) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not_signed_in' using errcode = '42501'; end if;
  insert into public.alert_prefs (user_id, email_alerts) values (auth.uid(), p_on)
    on conflict (user_id) do update set email_alerts = excluded.email_alerts, updated_at = now();
  return p_on;
end $$;

revoke all on function public.my_email_alerts() from public, anon;
revoke all on function public.set_email_alerts(boolean) from public, anon;
grant execute on function public.my_email_alerts() to authenticated;
grant execute on function public.set_email_alerts(boolean) to authenticated;

-- 4. The unsubscribe link in an email. Anyone holding the token can turn that person's alerts off, nothing else.
create or replace function public.alerts_unsubscribe(p_token uuid) returns boolean
language plpgsql security definer set search_path = '' as $$
declare n integer;
begin
  update public.alert_prefs set email_alerts = false, updated_at = now() where unsub_token = p_token;
  get diagnostics n = row_count;
  return n > 0;
end $$;
revoke all on function public.alerts_unsubscribe(uuid) from public;
grant execute on function public.alerts_unsubscribe(uuid) to anon, authenticated, service_role;

-- 5. Who to email: people with alerts on and a confirmed email address, watching any of the given companies.
--    Only the alert job can call it.
create or replace function public.alert_recipients(p_slugs text[])
returns table (email text, full_name text, unsub_token uuid, slugs text[])
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.alert_prefs (user_id)
    select distinct w.user_id from public.watchlist w where w.company_slug = any (p_slugs)
    on conflict (user_id) do nothing;
  return query
    select u.email::text,
           coalesce(u.raw_user_meta_data ->> 'full_name', u.raw_user_meta_data ->> 'name', '')::text,
           p.unsub_token,
           array_agg(w.company_slug order by w.company_slug)
    from public.watchlist w
    join auth.users u on u.id = w.user_id
    join public.alert_prefs p on p.user_id = w.user_id
    where w.company_slug = any (p_slugs)
      and p.email_alerts
      and u.email is not null
      and u.email_confirmed_at is not null
      and u.deleted_at is null
    group by u.email, u.raw_user_meta_data, p.unsub_token;
end $$;
revoke all on function public.alert_recipients(text[]) from public, anon, authenticated;
grant execute on function public.alert_recipients(text[]) to service_role;

-- 6. A random secret, kept in Supabase Vault, so only the scheduled job can start a run.
do $$
begin
  if not exists (select 1 from vault.secrets where name = 'alerts_cron_secret') then
    perform vault.create_secret(encode(extensions.gen_random_bytes(24), 'hex'), 'alerts_cron_secret');
  end if;
end $$;

create or replace function public.alerts_cron_secret() returns text
language sql stable security definer set search_path = '' as $$
  select decrypted_secret from vault.decrypted_secrets where name = 'alerts_cron_secret';
$$;
revoke all on function public.alerts_cron_secret() from public, anon, authenticated;
grant execute on function public.alerts_cron_secret() to service_role;

-- 7. Start a run now. The schedule below calls this every hour. You can also run:  select public.alerts_run_now();
create or replace function public.alerts_run_now() returns bigint
language sql security definer set search_path = '' as $$
  select net.http_post(
    url     := 'https://tqgikyodvusrsulkagxn.supabase.co/functions/v1/breach-alerts',
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-cron-secret', public.alerts_cron_secret()),
    body    := '{}'::jsonb,
    timeout_milliseconds := 60000
  );
$$;
revoke all on function public.alerts_run_now() from public, anon, authenticated;

select cron.unschedule('breach-alerts') where exists (select 1 from cron.job where jobname = 'breach-alerts');
select cron.schedule('breach-alerts', '17 * * * *', 'select public.alerts_run_now();');
