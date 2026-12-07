# MetaGo Android

Aplicativo offline com planejamento, rotas, reservas, cofrinho e valores em conta. O novo nome é MetaGo.

## Migração do RotaGo

O MetaGo usa o pacote Android `br.com.metago.offline`, separado do `br.com.rotago.offline`. A chave do APK antigo não estava disponível no novo ambiente; por escolha do usuário, o MetaGo não substitui nem apaga o aplicativo antigo.

1. No RotaGo, exporte o backup JSON.
2. Instale MetaGo-1.0.0.apk e use Restaurar backup.
3. Escolha o JSON do RotaGo e confira os registros.

Backups do RotaGo em versões 1 e 2 são aceitos. Novos backups usam a marca MetaGo e formato 2. Dados ficam somente no aparelho. Desinstalar ou limpar dados exige restaurar um backup externo para recuperar os registros.

## Compilação

Linux, Node.js >=22.13, Java >=21, keytool, curl e Python 3:

```sh
python3 build.py
```

O script verifica as ferramentas oficiais por checksum, compila o APK e cria uma assinatura MetaGo em `.signing/`. Guarde essa pasta de forma privada para poder assinar futuras atualizações. Ela nunca deve ser enviada ao GitHub ou à página pública de downloads.

## Hospedagem na conta Cloudflare do usuário

A pasta `cloudflare-metago/` na raiz do repositório contém a página e o APK, sem dados financeiros ou chaves privadas. Ela pode ser publicada por upload direto no Cloudflare Pages ou conectando este repositório com raiz `cloudflare-metago`, sem comando de build e com saída `.`.

## Verificação

Os testes cobrem cálculos, persistência, saldo por categoria, importação de backups antigos e isolamento das instalações. Compilação, alinhamento e assinatura do APK verificados. Ainda não validado em aparelho Android físico.


## Usar no navegador

A página Cloudflare oferece a escolha entre navegador e APK. O modo navegador substitui a página de escolha no mesmo endereço. Dados ficam locais ao perfil do navegador e não sincronizam automaticamente com Android. Os backups JSON são compatíveis entre os modos. A versão web inclui cache para reabertura offline após o primeiro acesso.

Para atualizar os arquivos estáticos de publicação, instale as dependências em android/web e execute `python3 scripts/build-metago-web.py` na raiz do repositório. O APK existente é preservado.
