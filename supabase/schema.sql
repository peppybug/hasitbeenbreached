-- Has it been Breached? — database setup for accounts.
-- Paste this whole file into Supabase → SQL Editor → New query, and click Run. Safe to run more than once.

-- 1. Watchlist: the companies each person has saved. Company names live in data/breaches.json on the site,
--    so a row only stores the company's page address (its "slug", e.g. "adobe").
create table if not exists public.watchlist (
  user_id      uuid        not null default auth.uid() references auth.users (id) on delete cascade,
  company_slug text        not null check (company_slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$' and char_length(company_slug) <= 120),
  added_at     timestamptz not null default now(),
  primary key (user_id, company_slug)
);

-- Only signed-in people, and only their own rows. Nobody can read anyone else's watchlist.
alter table public.watchlist enable row level security;

drop policy if exists "Read own watchlist" on public.watchlist;
create policy "Read own watchlist" on public.watchlist
  for select to authenticated using ((select auth.uid()) = user_id);

drop policy if exists "Add to own watchlist" on public.watchlist;
create policy "Add to own watchlist" on public.watchlist
  for insert to authenticated with check ((select auth.uid()) = user_id);

drop policy if exists "Remove from own watchlist" on public.watchlist;
create policy "Remove from own watchlist" on public.watchlist
  for delete to authenticated using ((select auth.uid()) = user_id);

revoke all on public.watchlist from anon, authenticated;
grant select, insert, delete on public.watchlist to authenticated;

-- At most 500 saved companies per person, so the table can't be filled up by abuse.
create or replace function public.watchlist_limit() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if (select count(*) from public.watchlist where user_id = new.user_id) >= 500 then
    raise exception 'watchlist_full' using errcode = 'P0001';
  end if;
  return new;
end $$;

drop trigger if exists watchlist_limit on public.watchlist;
create trigger watchlist_limit before insert on public.watchlist
  for each row execute function public.watchlist_limit();

-- 2. Let people delete their own account from the Settings page.
--    Deleting the account also deletes its watchlist (on delete cascade above).
create or replace function public.delete_my_account() returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then
    raise exception 'not_signed_in' using errcode = '42501';
  end if;
  delete from auth.users where id = auth.uid();
end $$;

revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
revoke all on function public.watchlist_limit() from public, anon, authenticated;
