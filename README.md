# FlareAds — site

Site institucional da FlareAds (assessoria em tráfego pago, Criciúma/SC), com painel admin.

## Estrutura
- `index.html`, `styles.css`, `site.js`: página principal (sem build, sem dependências).
- `admin.html`: painel com login (Supabase Auth), lista de contatos e configuração de pixels/tags.
- `privacidade.html`: política de privacidade (LGPD).
- `config.js`: URL e chave **pública** do Supabase, e o WhatsApp que recebe os leads.
- `supabase/schema.sql`: tabelas, regras de segurança (RLS) e lista de e-mails com acesso ao painel.
- `vercel.json`: URLs limpas (`/admin`), cache e `noindex` no painel.

## Publicação
Cada push na branch `main` publica automaticamente no Vercel.

## Acesso ao painel
Só e-mails da tabela `public.admins` veem os leads. Para dar acesso a outra pessoa:

```sql
insert into public.admins (email) values ('email@exemplo.com');
```

## Eventos de rastreamento
- Meta Pixel: `PageView`, `InicioFormulario`, `Lead`, `Contact`
- GA4: `form_start`, `generate_lead`, `contact`
- dataLayer (GTM): `form_inicio`, `form_etapa`, `lead_enviado`, `clique_whatsapp`, `clique_cta`, `video_play`
