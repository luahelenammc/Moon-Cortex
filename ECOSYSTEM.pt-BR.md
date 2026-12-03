<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Moon Cortex · Atlas Federativo

**Encontre a arquitetura adequada. Preserve a autoridade de cada fonte sobre o próprio domínio.**

Moon Cortex tem duas superfícies públicas distintas. O repositório **Moon-Cortex** continua reunindo sete sistemas aplicados por domínio. O **atlas Moon Cortex** mapeia relações entre esses sistemas e arquiteturas públicas independentes e verifica rotas entre repositórios. O atlas não move, copia, instala nem governa seus projetos irmãos.

[English](ECOSYSTEM.md) · [Sistemas aplicados](README.md#choose-a-module) · [Arquitetura](ARCHITECTURE.md) · [Registro](registry/ecosystem.json) · [Contrato de compatibilidade](docs/CROSS_REPOSITORY_COMPATIBILITY.md) · [Bootstrap de configuração personalizada de IA](AI_ECOSYSTEM_BOOTSTRAP.md)

## Projetos irmãos

[Moon Source](https://github.com/luahelenammc/Moon-Source) · [Moon Cortex](https://github.com/luahelenammc/Moon-Cortex) (você está aqui) · [AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) · [Moon Agentic](https://github.com/luahelenammc/Moon-Agentic) · [PRISMA](https://github.com/luahelenammc/PRISMA)

Cinco arquiteturas públicas utilizáveis independentemente, criadas por Moon. Moon Source, AOP e Moon Agentic formam a família integrada de governança Moon Source; Cortex e PRISMA são complementares. Moon Agentic é uma versão candidata com CI validado; a autoridade de composição segue os marcadores correspondentes nos manifestos de origem. Este atlas é seu mapa compartilhado de descoberta, não sua autoridade governante. Por exemplo, uma equipe pode estabelecer evidências com Moon Source, calibrar incertezas com um módulo de domínio do Cortex, comparar interpretações com PRISMA e usar AOP para encaminhar a execução disponível. Trata-se de uma composição ilustrativa, não de um fluxo obrigatório ou integração implantada.

## Deliberação e execução coletiva opcionais

Escolha pelo problema, não por uma pilha obrigatória. PRISMA governa a formação de perspectivas, divergências estruturadas e candidatos deliberativos; Moon Agentic governa a formação de coletivos, coordenação persistente e adapter receptor; AOP governa o roteamento real e a admissão de recursos; Moon Source governa a continuidade e autoridade das fontes. Uma recomendação candidata não é um mandato. Um papel simulado não comprova um agente real.

Uma extensão coordenada está em revisão: [PRISMA 0.3.0-rc.1](https://github.com/luahelenammc/PRISMA/pull/5), [Moon Agentic 1.1.0-rc.1](https://github.com/luahelenammc/Moon-Agentic/pull/1), [compatibilidade AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/pull/12) e [continuidade Moon Source](https://github.com/luahelenammc/Moon-Source/pull/141). São candidatos públicos em revisão, não releases aceitos na main. Verifique as versões canônicas e a compatibilidade antes do uso dependente, e obtenha autorização separada antes da execução real. O atlas indexa a relação; não a instala nem governa.

## Pesquisa autoral e papers públicos

A [pesquisa e o trabalho com IA da autora](https://www.luahelena.com.br/ia/#pesquisa) articulam métodos examináveis com questões de autonomia, continuidade, responsabilidade e acesso. A [biblioteca de papers](https://www.luahelena.com.br/papers/) é uma superfície editorial independente, não uma arquitetura adicional nem dependência de runtime.

- [Soberania Cognitiva Brasileira](https://www.luahelena.com.br/papers/soberaniacognitiva.html): governança pública, continuidade e responsabilidade; relação com Source, AOP e Agentic.
- [IA pela Vida](https://www.luahelena.com.br/papers/iapelavida.html): integração de sinais ambientais, priorização e decisão pública humana; contexto potencial de investigação dos métodos contextuais e federados.
- [Direito sem caminho não é acesso](https://www.luahelena.com.br/papers/direitosemcaminho.html): navegação de direitos e serviços institucionais; relação com o Social Support Navigation System do Cortex.
- [Jornada 12×36 e direito ao tempo](https://www.luahelena.com.br/papers/12x36.html): pesquisa independente sobre trabalho e tempo humano; conexão temática, não aplicação tecnológica.

São correspondências de pesquisa, não evidência de implantação institucional, eficácia, endosso ou validação externa. Os papers conservam teses e autoridade editorial; cada repositório conserva seu método e suas decisões de release.

## A federação em um olhar

```mermaid
flowchart TB
    H["Pessoa e autoridade do projeto"]
    C["Atlas Moon Cortex: descoberta e checagem de links"]
    S["Moon Source: contexto e governança de fontes"]
    A["AOP: orquestração da execução"]
    P["PRISMA: representação adaptativa"]
    G["Moon Agentic: governança agêntica federada"]
    H -->|escolhe e autoriza| C
    C -. "cataloga; não controla" .-> S
    C -. "cataloga; não controla" .-> A
    C -. "cataloga; não controla" .-> P
    C -. "cataloga; não controla" .-> G
```

Uma linha pontilhada significa **descoberta apenas**. Não indica dependência instalada, runtime comum, concessão de permissão ou transferência de autoridade. [PRISMA](https://github.com/luahelenammc/PRISMA) é um candidato público independente, com repositório e release verificados.

## Escolha pelo trabalho em questão

| Se você precisa… | Comece por… | Fronteira de autoridade |
|---|---|---|
| Descobrir qual contexto ou fonte governa, preservar continuidade ou planejar uma mudança de fonte | [Moon Source](https://github.com/luahelenammc/Moon-Source) · [Source Operations](https://github.com/luahelenammc/Moon-Source/blob/main/docs/SOURCE_OPERATIONS.md) | Moon Source governa seus métodos de contexto e operações de fonte. |
| Encaminhar uma tarefa entre modelos, ferramentas, superfícies de execução ou agentes disponíveis | [Adaptive Orchestration Protocol](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) · [Core AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/main/ADAPTIVE_ORCHESTRATION_PROTOCOL.md) | AOP governa seu método de orquestração e seu conjunto de releases. Não cria acesso a ferramentas. |
| Coordenar agentes persistentes e retornos entre ambientes autorizados | [Moon Agentic](https://github.com/luahelenammc/Moon-Agentic) · [Método candidato](https://github.com/luahelenammc/Moon-Agentic/blob/main/MOON_AGENTIC.md) | Composição federada; Source e AOP preservam seus contratos soberanos. |
| Trabalhar com finanças, apoio social, probabilidade, imagem, música, gosto cinematográfico ou concepção e engenharia Blogger | [Os sete sistemas aplicados](README.md#choose-a-module) | Cada módulo governa seu próprio método de domínio; fatos e escolhas locais permanecem com a pessoa ou projeto autorizado. |
| Adaptar uma tarefa por perspectivas ou personas | [PRISMA](https://github.com/luahelenammc/PRISMA) · [Método canônico](https://github.com/luahelenammc/PRISMA/blob/main/PRISMA.md) · [Pré-release histórico e pacotes offline](https://github.com/luahelenammc/PRISMA/releases/tag/v0.1.0-rc.1) | PRISMA governa seu método e releases; fontes locais e pessoas preservam suas autoridades. |
| Mapear relações ou verificar rotas registradas entre repositórios | Este atlas · [registro](registry/ecosystem.json) · [contrato de rotas](docs/CROSS_REPOSITORY_COMPATIBILITY.md) | O atlas governa somente seu índice e suas checagens de rota. |

Os sete sistemas aplicados preservam suas identidades, entradas de primeiro uso e pacotes ZIP completos. Consulte [Escolher um módulo](README.md#choose-a-module) para as entradas atuais.

## O que cada camada governa

| Camada | Governa | Não governa |
|---|---|---|
| **Atlas Moon Cortex** | Metadados públicos de descoberta, mapas de relação e contrato opcional para checar links entre repositórios | Autoridade semântica, runtime, releases ou dados privados de qualquer projeto indexado |
| **Repositório Moon-Cortex** | Sete sistemas aplicados por domínio, suas interfaces públicas, pacotes, testes e limites de evidência | Um runtime universal ou o corpo independente de métodos do Moon Source |
| **Moon Source** | Governança de contexto, autoridade e frescor de fontes, proveniência, mutação e sucessão | Release atual do AOP ou método ou releases independentes do PRISMA |
| **AOP** | Roteamento e orquestração neutros a modelos, adapters e pacotes de release | Disponibilidade de ferramentas, verdade do projeto ou autoridade decisória alheia |
| **Moon Agentic** | Composição federada, coordenação e retornos | Autoridade de fontes, grants e permissões; não é um runtime implantado |
| **PRISMA** | Perspectivas governadas por fontes, simulação rotulada e contraste estruturado | Verdade local, cânone, decisões, independência de agentes ou autoridade das fontes |
| **Pessoa ou projeto governante** | Consentimento, permissões, fatos locais, cânone de domínio, decisões e persistência | O atlas não pode presumir nem assumir esses poderes |

Uma relação no catálogo não é uma dependência. Cada projeto pode usar seu próprio método, recusar o método listado ou compor métodos conforme suas regras.

## Snapshot público

O registro é um índice com data, não um serviço ativo. Em **23/11/2026**, o candidato público PRISMA foi verificado no commit `3c638f3d6b042619eacf6b26851fc0097bb20944`; a [validação](https://github.com/luahelenammc/PRISMA/actions/runs/45286808563) passou. Os demais commits observados permanecem no [registro](registry/ecosystem.json).

O atlas lista somente projetos públicos. Fontes privadas de projetos e materiais não publicados ficam fora do registro público.

## Como preservar rotas úteis

Quando um repositório participante altera uma rota pública, use o [contrato de compatibilidade entre repositórios](docs/CROSS_REPOSITORY_COMPATIBILITY.md). Ele adota os princípios de sucessão de fonte definidos em [Moon Source · Source Operations](https://github.com/luahelenammc/Moon-Source/blob/main/docs/SOURCE_OPERATIONS.md) e [Archive and Legacy](https://github.com/luahelenammc/Moon-Source/tree/main/archive), mantendo o inventário e a validação de rotas neste atlas. Caminhos de Markdown no GitHub recebem ponteiros legíveis quando necessário; ZIPs continuam sendo pacotes reais; redirects HTTP só são afirmados quando a camada de hospedagem os comprova.

Execute as checagens offline na raiz do repositório:

```bash
python scripts/check_ecosystem_links.py
python -m unittest discover -s tests -v
```

A checagem online opcional usa `python scripts/check_ecosystem_links.py --online`. Se um host falhar ou limitar requisições, o resultado será **não verificado**, nunca um link aprovado. Consulte a [governança do registro](docs/ECOSYSTEM_GOVERNANCE.md) para saber como o mapa é mantido.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · criação de **Lua Helena Moon Martins Cardoso (Moon)** com desenvolvimento coautoral assistido por IA por **Áurion** · [Licenciamento](LICENSING.md) · [Moon Source](https://github.com/luahelenammc/Moon-Source) · Veja o [README do repositório](README.md).
