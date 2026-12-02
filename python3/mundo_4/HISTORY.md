# HISTORY — A História da Programação Orientada a Objetos

## 1. O que significa POO?

Existem duas siglas utilizadas para representar o mesmo conceito:

- **POO** → Programação Orientada a Objetos.
- **OOP** → *Object-Oriented Programming*.

A Programação Orientada a Objetos é um paradigma de programação que organiza o código utilizando objetos, que podem reunir **dados (atributos) e comportamentos (métodos)**.

### Principal objetivo da POO

Representar entidades e conceitos do mundo real — ou elementos abstratos — dentro de sistemas computacionais.

Por exemplo, em um sistema escolar, podemos representar um aluno como um objeto que possui:

- **Atributos:** nome, idade e matrícula.
- **Métodos:** estudar, consultar notas e atualizar dados.

Os objetos não precisam representar apenas coisas físicas. Uma conta bancária, um pedido de compra ou uma conexão de rede também podem ser representados por objetos.

## 2. De onde surgiu a POO?

O desenvolvimento da POO está relacionado à evolução da computação e à busca por maneiras mais organizadas de construir e manter softwares.

Durante as décadas de 1960 e 1970, os sistemas computacionais se tornaram cada vez mais complexos. A dificuldade de desenvolver, compreender, testar e manter programas contribuiu para o debate sobre a chamada **crise do software**.

A expressão ficou conhecida durante a conferência de engenharia de software da OTAN, em 1968. Entre os problemas discutidos estavam atrasos, custos elevados e dificuldades para entregar softwares confiáveis.

A POO não foi a única resposta para esses problemas, mas se tornou uma abordagem importante para organizar sistemas complexos.

Podemos relacionar essa evolução a uma ideia simples:

> Quando os problemas se tornam mais complexos, precisamos desenvolver maneiras melhores de resolvê-los.

## 3. TIMELINE — A evolução da programação

### Décadas de 1940 e 1950 — Linguagem de máquina e Assembly

Os primeiros computadores eram programados com instruções de baixo nível, próximas da linguagem compreendida diretamente pelo processador.

A linguagem de máquina utiliza códigos binários. O Assembly permite representar instruções por meio de mnemônicos, como `MOV` e `ADD`.

Exemplo ilustrativo em Assembly, na sintaxe NASM para x86:

| Código          | Descrição                                                 |
|-----------------|:---------------------------------------------------------:|
| `section .data` | Define a seção que contém os dados inicializados.         |
| `n1 dd 10`      | Declara `n1` com o valor inicial 10, reservando espaço para um dado de 32 bits. |
| `n2 dd 20`      | Declara `n2` com o valor inicial 20.                      |
| `s dd 0`        | Declara `s` com o valor inicial 0 para armazenar a soma.  |
| `_start:`       | Define um rótulo que pode ser utilizado como ponto de entrada do programa, conforme a configuração de montagem e ligação. |
| `mov eax, [n1]` | Copia o valor armazenado em `n1` para o registrador `EAX`.|
| `add eax, [n2]` | Soma o valor de `n2` ao conteúdo de `EAX`.                |
| `mov [s], eax`  | Armazena o resultado da soma na variável `s`.             |

**Observação:** o trecho acima ilustra a declaração de dados e as instruções de soma. Para formar um programa NASM executável completo, ainda seria necessário incluir a seção de código e, conforme o ambiente, as instruções de encerramento.

### Décadas de 1950 e 1960 — Linguagens de alto nível

As linguagens de alto nível passaram a permitir que os programadores expressassem soluções de maneira mais próxima da lógica humana, sem precisar escrever cada operação diretamente em Assembly.

Alguns exemplos importantes:

- **FORTRAN (1957):** voltada principalmente para cálculos científicos e numéricos.
- **COBOL (1959–1960):** desenvolvida para aplicações comerciais e processamento de dados.
- **BASIC (1964):** criada para facilitar o aprendizado e o uso da programação.
- **ALGOL 60 (1960):** influenciou o desenvolvimento de estruturas e conceitos importantes das linguagens posteriores.

Essas linguagens ajudaram a tornar os programas mais legíveis e facilitaram a criação de sistemas cada vez maiores.

### Década de 1960 — Programação estruturada

À medida que os programas cresciam, tornou-se importante controlar melhor o fluxo de execução e reduzir a complexidade do código.

O matemático e cientista da computação **Edsger W. Dijkstra**, nascido nos Países Baixos, foi uma das figuras importantes desse movimento.

Em 1968, publicou o artigo *Go To Statement Considered Harmful*, no qual criticou o uso excessivo da instrução `GOTO`, que permite saltar para outro ponto do código.

O debate sobre programação estruturada valorizou o uso de estruturas de controle mais organizadas, como:

- `if` e `else` — decisões;
- `for` e `while` — repetições;
- funções e procedimentos — organização de tarefas.

Dijkstra não inventou sozinho essas estruturas. Sua contribuição foi importante para a discussão sobre como escrever programas mais claros e fáceis de analisar.

### Décadas de 1960 e 1970 — Programação modular

A programação modular organiza um sistema em partes menores, chamadas módulos, cada uma responsável por determinadas tarefas.

Essa abordagem facilita:

- A manutenção do código.
- A reutilização de componentes.
- A divisão do trabalho entre programadores.
- A compreensão de sistemas complexos.

A programação modular não surgiu de uma única vez em um ano específico. Ela se desenvolveu progressivamente e pode ser utilizada junto com outros paradigmas, inclusive a POO.

### Década de 1960 — O nascimento dos conceitos da POO

Um marco fundamental foi o desenvolvimento da linguagem **SIMULA**, na Noruega.

Dois pesquisadores tiveram participação essencial:

**Kristen Nygaard (1926–2002)**  

Foi um cientista da computação norueguês que pesquisava simulação de sistemas. Seu trabalho ajudou a estabelecer as bases para representar entidades de um sistema computacional com estados e comportamentos.

**Ole-Johan Dahl (1931–2002)**  

Foi um cientista da computação norueguês e colaborador de Nygaard no desenvolvimento da SIMULA. Contribuiu decisivamente para os conceitos de classes, objetos, herança e outras ideias que influenciaram a POO.

A primeira versão da SIMULA foi desenvolvida no início da década de 1960, e a **SIMULA 67**, apresentada em 1967, consolidou conceitos fundamentais da programação orientada a objetos.

A linguagem foi inicialmente criada para simulação de sistemas, e não simplesmente para resolver todos os problemas de programação existentes.

### Década de 1970 — Alan Kay e a linguagem Smalltalk

Outro nome essencial para a história da POO é **Alan Curtis Kay**, cientista da computação norte-americano.

Kay trabalhou no centro de pesquisa Xerox PARC, onde participou do desenvolvimento de ideias que influenciaram a computação pessoal, as interfaces gráficas e a programação orientada a objetos.

Entre suas principais contribuições estão:

- O desenvolvimento da linguagem **Smalltalk**, com a colaboração de outros pesquisadores.
- A popularização de uma visão da computação baseada em objetos que interagem por meio de mensagens.
- O conceito do **Dynabook**, uma proposta de computador pessoal portátil voltado também à educação de crianças.

O Dynabook foi uma visão de computador educacional, e não um produto comercial lançado naquela época.

Enquanto a SIMULA foi pioneira na introdução de conceitos como classes e objetos, a Smalltalk ajudou a desenvolver e difundir uma abordagem mais abrangente de programação orientada a objetos.

Por isso, é importante reconhecer que a POO foi construída por diferentes pesquisadores e equipes, e não inventada por uma única pessoa.

### Final da década de 1980 e década de 1990 — Popularização da POO

A POO ganhou espaço em diversas linguagens e ferramentas de desenvolvimento.

Alguns exemplos:

- **C++:** começou a ser desenvolvido por Bjarne Stroustrup em 1979, com o nome *C with Classes*, e recebeu o nome C++ em 1983.
- **Objective-C:** combinou características da linguagem C com conceitos inspirados na Smalltalk.
- **Java:** foi desenvolvido pela equipe liderada por James Gosling na Sun Microsystems e lançado publicamente em 1995.
- **Python:** começou a ser desenvolvido por Guido van Rossum no final de 1989 e teve sua primeira versão pública lançada em 1991.

Python é uma linguagem multiparadigma: permite programar com funções, módulos e objetos. Portanto, ela não surgiu na década de 1960 nem foi criada diretamente em resposta à crise do software.

## 4. Os quatro pilares da POO

Ao estudar POO, encontraremos quatro conceitos frequentemente apresentados como seus pilares:

1. **Abstração:** representar somente os aspectos relevantes de algo para determinado sistema.
2. **Encapsulamento:** organizar e proteger o acesso aos dados e às operações de um objeto.
3. **Herança:** permitir que uma classe derive características de outra, quando essa relação fizer sentido.
4. **Polimorfismo:** permitir que uma mesma interface ou operação apresente comportamentos diferentes conforme o objeto envolvido.

Esses conceitos serão aprofundados ao longo dos estudos.

## 5. O que são OOAD e UML?

### OOAD — Object-Oriented Analysis and Design

Em português: **Análise e Projeto Orientados a Objetos**.

É uma abordagem de desenvolvimento de software que utiliza conceitos da POO para compreender um problema, identificar objetos e definir a estrutura de uma solução antes ou durante sua implementação.

Podemos dividir o processo, de maneira simplificada, em:

- **Análise:** compreender o problema e identificar os requisitos e conceitos relevantes.
- **Projeto:** planejar classes, objetos, relacionamentos e responsabilidades.
- **Implementação:** transformar o projeto em código executável.

### UML — Unified Modeling Language

Em português: **Linguagem de Modelagem Unificada**.

A UML é uma linguagem padronizada de modelagem visual utilizada para representar e documentar sistemas de software.

Ela não é uma linguagem de programação e não substitui o código. Seu objetivo é ajudar as pessoas a visualizar, especificar e comunicar a estrutura e o comportamento de um sistema.

A UML começou a ser unificada na década de 1990, a partir do trabalho de **Grady Booch, James Rumbaugh e Ivar Jacobson**, conhecidos como *The Three Amigos*. A versão UML 1.1 foi adotada pelo Object Management Group (OMG) em 1997.

Um dos diagramas mais conhecidos é o **diagrama de classes**, que representa classes, atributos, métodos e relacionamentos.

## 6. Resumo do aprendizado

A história da POO não é apenas a história de uma linguagem. É a história da busca por maneiras melhores de representar problemas, organizar programas e desenvolver sistemas cada vez mais complexos.

A SIMULA, com Nygaard e Dahl, estabeleceu conceitos fundamentais. Alan Kay e a equipe da Smalltalk ampliaram a visão da programação baseada em objetos. Outros pesquisadores e linguagens contribuíram para a evolução e a popularização do paradigma.

Hoje, a POO é utilizada em diversas linguagens, como Python, Java, C++ e C#.

## 7. Fontes para aprofundamento

- [Computer History Museum — Alan Kay](https://computerhistory.org/profile/alan-kay-2/)
- [Universidade de Oslo — Bibliografia histórica da SIMULA](https://www.mn.uio.no/english/services/it/simula/bibliography/index.html)
- [Arquivo de Edsger Dijkstra — História da programação estruturada](https://www.cs.utexas.edu/~EWD/transcriptions/EWD13xx/EWD1308.html)
- [Documentação oficial do Python — História da linguagem](https://docs.python.org/3/license.html)
- [Object Management Group — História da UML](https://www.omg.org/uml/why-uml-is-important.htm)
