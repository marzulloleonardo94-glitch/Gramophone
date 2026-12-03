# Player de Música (fork do Gramophone)

App Android pessoal para tocar música local organizada por pastas. Fork de https://github.com/FoedusProgramme/Gramophone (GPLv3). Uso pessoal, celular e tablet.

## Objetivo
Tocar música sem frescura, com visual bonito. Capa do álbum sempre em destaque. Tema escuro sempre.
O visual está descrito em `DESIGN.md`: siga esse arquivo em toda mudança de interface.

## Regras do produto
- A fila é sempre a pasta (ou a pasta em modo aleatório). Sem recomendações nem sugestão de "próxima".
- Sem playlists e sem letras: esconder da interface, sem apagar o código, para facilitar merges com o upstream.
- Tema escuro fixo. Não oferecer tema claro.
- A tela inicial é a aba de Pastas.

## Privacidade (obrigatório)
- O app NÃO pode ter acesso à internet: remover `android.permission.INTERNET` (e `ACCESS_NETWORK_STATE`) do manifesto final, inclusive as que vêm de dependências (usar `tools:node="remove"`).
- Sem analytics, crash reporting, anúncios ou qualquer SDK que envie dados. Se encontrar algum no `build.gradle`, remover.
- Permissões permitidas: leitura de áudio (`READ_MEDIA_AUDIO` / `READ_EXTERNAL_STORAGE` em versões antigas), leitura de imagens para as capas da pasta (`READ_MEDIA_IMAGES` / `READ_MEDIA_VISUAL_USER_SELECTED`), notificações, serviço em primeiro plano de mídia, `WAKE_LOCK`. Qualquer outra: perguntar antes.

## Identidade do app
- Mudar `applicationId` para `com.leo.player` (instala ao lado do Gramophone original) e o nome exibido para "Player".
- Keystore e `package.properties` ficam FORA do git (conferir o `.gitignore`).

## Fluxo de trabalho
- Trabalhar em blocos pequenos. Ao fim de cada bloco: compilar, instalar com `instalar.bat` e fazer commit com mensagem clara em português.
- `instalar.bat` compila o debug e instala em todos os aparelhos conectados via adb (celular e tablet, depuração sem fio).
- Manter o remoto `upstream` apontando para o repositório original. Ao atualizar: `git fetch upstream`, merge e resolver conflitos preservando as nossas mudanças.
- Preferir mudar temas, estilos e layouts a reescrever lógica de reprodução (Media3/serviço), que já funciona.

## Comunicação
- Responder em português, de forma objetiva.
- Não sugerir passos manuais repetitivos: automatizar com script quando algo for se repetir.
