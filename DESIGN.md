# Design: Player de Música

Referência visual aprovada (canvas): https://claude.ai/artifact/YW5nmKKBAYxzaCbQCBPvve
Inspiração geral: players escuros com capa grande e fundo que acompanha a cor do álbum. Layout e cores próprios.

## Princípios
- Tema escuro sempre.
- A capa do álbum é o elemento principal de todas as telas.
- Pouca coisa na tela: só o que serve para tocar música.
- Fundo das telas de reprodução tingido com a cor dominante da capa (Palette/Monet a partir da arte do álbum), em degradê até o fundo base.

## Cores
| Uso | Cor |
|---|---|
| Fundo base | #0B0B0D |
| Superfície (sidebar, cards) | #111114 |
| Superfície elevada (mini player, chips) | #1C1C20 |
| Botão secundário | #26262B |
| Texto principal | #F4F4F5 |
| Texto secundário | #A1A1AA |
| Texto secundário sobre fundo tingido | #D4D4D8 |
| Destaque (faixa tocando, quando não usar cor do álbum) | #E8A54B |
| Linha de faixa tocando | destaque com 8% de opacidade |
| Trilha da barra de progresso | branco 18–20% |

Botão principal (Tocar/Pausar): círculo branco #F4F4F5 com ícone escuro.

## Tipografia
- Fonte: Inter.
- Título de tela: 28–32 px, peso 700, tracking -0.02em.
- Nome da faixa em "tocando agora": 24 px (celular), 22 px (painel tablet), 40 px (modo aberto), peso 700.
- Itens de lista: 15 px, peso 500–600. Subtexto: 12–13 px, cor secundária.
- Relógio do modo aberto: 96 px, peso 300.

## Formas
- Capas: cantos 6 px (miniaturas), 10–14 px (grandes), 18 px (modo aberto). Sombra escura forte nas capas grandes.
- Botões em pílula (raio total), altura 44 px. Alvos de toque mínimos de 44 px.
- Ícones de traço simples (2 px).

## Telas: celular (retrato)
1. **Pastas (inicial)**: título "Pastas" + botões buscar/ordenar. Linha com caminho e totais. Grade de 2 colunas: capa quadrada da pasta (capa do primeiro álbum), nome, nº de faixas. Mini player fixo acima da barra inferior (capa, faixa, artista · pasta, pausar, progresso fino de 2 px na base). Barra inferior: Pastas, Todas, Artistas.
2. **Dentro da pasta**: fundo do topo tingido pela capa. Voltar. Capa 200 px centralizada, nome da pasta, caminho · nº de faixas · duração total. Botões "Tocar" (branco) e "Aleatório" (cinza). Lista: subpastas primeiro (ícone de pasta), depois faixas (miniatura 48 px, título, artista · álbum, duração). Faixa tocando em cor de destaque com fundo leve.
3. **Tocando agora**: fundo em degradê da cor da capa até o fundo base. Topo: minimizar + "Tocando da pasta" / nome da pasta. Capa quase na largura total (342 px em 390 px). Faixa, artista · álbum. Barra de progresso com bolinha e tempos. Controles: aleatório, anterior, play/pause grande (76 px), próxima, repetir. Rodapé: chip "A seguir: [próxima faixa da pasta]" que abre a fila.

## Telas: tablet (paisagem)
4. **Biblioteca + tocando** (três colunas):
   - Esquerda (280 px): lista de pastas com miniatura da capa, pasta atual destacada.
   - Centro: nome e caminho da pasta, botões "Tocar pasta" e "Aleatório", lista numerada de faixas.
   - Direita (400 px): painel fixo do que está tocando com fundo tingido, capa 340 px, faixa, progresso, controles e botão para o modo aberto.
5. **Modo aberto (deixar ligado)**: tela cheia com fundo radial na cor da capa. Capa grande (560 px) à esquerda. À direita: relógio grande e data no topo; embaixo, "Pasta X · faixa N de M", nome da faixa, artista · álbum, progresso, anterior / play-pause / próxima e "A seguir". Ícone no canto para sair.
   - Manter a tela ligada só nesse modo (`FLAG_KEEP_SCREEN_ON`).
   - Proteção contra marca na tela: deslocar o conteúdo alguns pixels a cada poucos minutos.
   - Escurecer o brilho à noite.

Tablet em retrato: usar o layout do celular, com elementos maiores.
