-- FlareAds: banco do site (leads, configurações de pixels/tags e acesso ao painel)

-- Quem pode entrar no painel. Só e-mails desta lista veem os leads,
-- mesmo que alguém consiga criar uma conta no projeto.
create table if not exists public.admins (
  email text primary key check (email = lower(email)),
  created_at timestamptz not null default now()
);
insert into public.admins (email) values ('flareadscontato@gmail.com') on conflict do nothing;

create or replace function public.is_admin()
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where email = lower(coalesce(auth.jwt() ->> 'email', '')));
$$;
revoke all on function public.is_admin() from public;
grant execute on function public.is_admin() to authenticated;
revoke execute on function public.is_admin() from anon;

create table if not exists public.leads (
  id           uuid primary key default gen_random_uuid(),
  created_at   timestamptz not null default now(),
  nome         text not null check (char_length(nome) between 1 and 120),
  whatsapp     text not null check (char_length(whatsapp) between 8 and 30),
  empresa      text not null check (char_length(empresa) between 1 and 160),
  segmento     text check (char_length(segmento) <= 80),
  faturamento  text check (char_length(faturamento) <= 80),
  trafego      text check (char_length(trafego) <= 120),
  status       text not null default 'Novo',
  observacoes  text,
  utm_source   text check (char_length(utm_source) <= 300),
  utm_medium   text check (char_length(utm_medium) <= 300),
  utm_campaign text check (char_length(utm_campaign) <= 300),
  utm_content  text check (char_length(utm_content) <= 300),
  utm_term     text check (char_length(utm_term) <= 300),
  gclid        text check (char_length(gclid) <= 300),
  fbclid       text check (char_length(fbclid) <= 300),
  pagina       text check (char_length(pagina) <= 2000),
  referrer     text check (char_length(referrer) <= 2000)
);
create index if not exists leads_created_at_idx on public.leads (created_at desc);

create table if not exists public.site_settings (
  id               int primary key default 1 check (id = 1),
  meta_pixel_id    text,
  ga4_id           text,
  gtm_id           text,
  google_ads_id    text,
  google_ads_label text,
  head_code        text,
  updated_at       timestamptz not null default now()
);
insert into public.site_settings (id) values (1) on conflict (id) do nothing;

alter table public.admins enable row level security;
alter table public.leads enable row level security;
alter table public.site_settings enable row level security;

-- admins: cada admin enxerga a lista; ninguém altera pelo site.
drop policy if exists "admin le admins" on public.admins;
create policy "admin le admins" on public.admins for select to authenticated using (public.is_admin());

-- Visitantes: só ENVIAM um lead novo (não leem nem alteram nada).
drop policy if exists "visitante envia lead" on public.leads;
create policy "visitante envia lead" on public.leads
  for insert to anon
  with check (status = 'Novo' and observacoes is null);

-- Painel: só admins leem, atualizam e apagam leads.
drop policy if exists "admin le leads" on public.leads;
create policy "admin le leads" on public.leads for select to authenticated using (public.is_admin());
drop policy if exists "admin atualiza leads" on public.leads;
create policy "admin atualiza leads" on public.leads for update to authenticated using (public.is_admin()) with check (public.is_admin());
drop policy if exists "admin apaga leads" on public.leads;
create policy "admin apaga leads" on public.leads for delete to authenticated using (public.is_admin());

-- Configurações: o site lê (precisa saber quais pixels carregar); só admins alteram.
drop policy if exists "site le configuracoes" on public.site_settings;
create policy "site le configuracoes" on public.site_settings for select to anon, authenticated using (true);
drop policy if exists "admin altera configuracoes" on public.site_settings;
create policy "admin altera configuracoes" on public.site_settings for update to authenticated using (public.is_admin()) with check (public.is_admin());

revoke all on public.leads, public.site_settings, public.admins from anon, authenticated;
grant insert on public.leads to anon;
grant select, update, delete on public.leads to authenticated;
grant select on public.site_settings to anon, authenticated;
grant update on public.site_settings to authenticated;
grant select on public.admins to authenticated;

-- Visitas do site (contador do painel)
create table if not exists public.page_views (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  visitante   text not null check (char_length(visitante) between 8 and 64),
  pagina      text check (char_length(pagina) <= 300),
  origem      text check (char_length(origem) <= 120),
  campanha    text check (char_length(campanha) <= 300),
  dispositivo text check (dispositivo in ('celular','computador','tablet'))
);
-- (políticas e a função painel_resumo estão na migração "visitas_do_site" do projeto)
