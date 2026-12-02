# Fundamentos da POO com Python

Neste material, vou explicar os principais conceitos da Programação Orientada a Objetos (POO) usando um exemplo simples: a fabricação de biscoitos.

A ideia é entender como funcionam as classes, os objetos, os atributos e os métodos, relacionando cada conceito com algo do nosso dia a dia.

## Índice

- [Fundamentos da POO com Python](#fundamentos-da-poo-com-python)
  - [Índice](#índice)
  - [1. Classes](#1-classes)
  - [2. Objetos](#2-objetos)
  - [3. Atributos](#3-atributos)
  - [4. Métodos](#4-métodos)
  - [5. Construtor `__init__`](#5-construtor-__init__)
  - [6. `self`](#6-self)
  - [7. Instanciação](#7-instanciação)
  - [8. Estado de um objeto](#8-estado-de-um-objeto)
  - [9. Resumo](#9-resumo)
  - [Considerações finais](#considerações-finais)

---

## 1. Classes

Para entender o que é uma classe, imagine uma fábrica de biscoitos. Antes de começar a produção, precisamos de um molde que sirva de referência para criar os biscoitos.

Na programação, a classe funciona de maneira parecida: ela define a estrutura que será utilizada para criar os objetos.

Em Python, podemos criar uma classe assim:

```python
class Biscoito:
    pass
```

Nesse exemplo, criamos uma classe chamada `Biscoito`. O `pass` está ali porque ainda não adicionamos nada dentro dela.

Por enquanto, temos apenas o molde. Depois, podemos definir as características e as ações dos nossos biscoitos.

## 2. Objetos

Se a classe é o molde, o objeto é o biscoito que produzimos a partir dele.

Podemos usar a mesma classe para criar vários objetos:

```python
class Biscoito:
    pass


biscoito1 = Biscoito()
biscoito2 = Biscoito()
```

Aqui, criamos dois objetos utilizando a classe `Biscoito`.

Mais tarde, podemos definir que um deles será de chocolate e o outro de morango. Mesmo tendo sido criados a partir da mesma classe, eles podem ter informações diferentes.

Isso é uma das vantagens da POO: podemos utilizar uma mesma estrutura para criar vários objetos.

## 3. Atributos

Agora que temos nossos biscoitos, precisamos definir suas características. Afinal, eles podem ter sabores, formatos e tamanhos diferentes.

Na programação, essas informações são chamadas de **atributos**.

Veja como podemos adicionar alguns atributos à classe:

```python
class Biscoito:
    def __init__(self, sabor, formato, tamanho):
        self.sabor = sabor
        self.formato = formato
        self.tamanho = tamanho


biscoito1 = Biscoito("Chocolate", "Redondo", "Grande")
biscoito2 = Biscoito("Morango", "Quadrado", "Pequeno")

print(biscoito1.sabor)
print(biscoito2.sabor)
```

Resultado:

```text
Chocolate
Morango
```

Observe que cada biscoito tem seu próprio sabor. O primeiro é de chocolate, enquanto o segundo é de morango.

Os atributos funcionam justamente para guardar essas informações de cada objeto.

## 4. Métodos

Além de ter características, nossos biscoitos também podem realizar ações. Por exemplo, podemos assá-los ou mostrar suas informações.

Na POO, as funções definidas dentro de uma classe são chamadas de **métodos**.

Vamos adicionar duas ações à nossa classe:

```python
class Biscoito:
    def __init__(self, sabor):
        self.sabor = sabor

    def assar(self):
        print(f"O biscoito de {self.sabor} está assando!")

    def mostrar_sabor(self):
        print(f"Este biscoito é de {self.sabor}.")


biscoito = Biscoito("Chocolate")

biscoito.assar()
biscoito.mostrar_sabor()
```

Resultado:

```text
O biscoito de Chocolate está assando!
Este biscoito é de Chocolate.
```

Perceba que criamos os métodos `assar()` e `mostrar_sabor()`. Depois, chamamos cada um deles utilizando o objeto `biscoito`.

Resumindo: os atributos guardam as informações, enquanto os métodos representam as ações que podemos realizar.

## 5. Construtor `__init__`

Você deve ter percebido que o método `__init__` apareceu nos exemplos anteriores. Mas qual é a função dele?

O `__init__` é executado automaticamente quando criamos uma instância da classe. Ele é utilizado para preparar o objeto, definindo seus valores iniciais.

Por exemplo:

```python
class Biscoito:
    def __init__(self, sabor):
        self.sabor = sabor


biscoito = Biscoito("Chocolate")

print(biscoito.sabor)
```

Resultado:

```text
Chocolate
```

Quando escrevemos `Biscoito("Chocolate")`, estamos informando o sabor que queremos para aquele biscoito.

O `__init__` recebe essa informação e a utiliza para inicializar o atributo `sabor`.

É como preencher as informações de um biscoito no momento em que ele é criado.

## 6. `self`

O `self` pode parecer um pouco estranho no começo, mas sua ideia é simples: ele permite que um objeto acesse seus próprios atributos e métodos.

Vamos imaginar que temos dois biscoitos com sabores diferentes:

```python
class Biscoito:
    def __init__(self, sabor):
        self.sabor = sabor

    def mostrar_sabor(self):
        print(f"Sabor: {self.sabor}")


biscoito1 = Biscoito("Chocolate")
biscoito2 = Biscoito("Morango")

biscoito1.mostrar_sabor()
biscoito2.mostrar_sabor()
```

Resultado:

```text
Sabor: Chocolate
Sabor: Morango
```

Mas por que cada um mostra um sabor diferente?

Isso acontece porque o `self` permite que o método acesse os dados do objeto que chamou a ação.

Quando chamamos `biscoito1.mostrar_sabor()`, ele acessa o sabor de `biscoito1`. Quando chamamos `biscoito2.mostrar_sabor()`, acessa o sabor de `biscoito2`.

**Dica:** sempre que encontrar `self.sabor`, pense no atributo `sabor` daquele objeto específico.

## 7. Instanciação

O nome parece complicado, mas o conceito é tranquilo: **instanciar uma classe significa criar um objeto a partir dela**.

Veja este exemplo:

```python
class Biscoito:
    def __init__(self, sabor):
        self.sabor = sabor


biscoito1 = Biscoito("Chocolate")
biscoito2 = Biscoito("Baunilha")
```

Nas duas últimas linhas, estamos criando instâncias da classe `Biscoito`.

Cada chamada a `Biscoito(...)` cria um novo objeto, que pode receber informações diferentes.

Portanto, quando ouvir falar em instância ou instanciação, lembre-se de que estamos falando da criação de objetos a partir de uma classe.

## 8. Estado de um objeto

O estado de um objeto corresponde aos valores que seus atributos possuem em determinado momento.

Vamos usar o exemplo de um biscoito que ainda precisa ir ao forno:

```python
class Biscoito:
    def __init__(self, sabor):
        self.sabor = sabor
        self.assado = False

    def assar(self):
        self.assado = True


biscoito = Biscoito("Chocolate")

print(biscoito.assado)

biscoito.assar()

print(biscoito.assado)
```

Resultado:

```text
False
True
```

No início, o atributo `assado` possui o valor `False`, indicando que o biscoito ainda não foi assado.

Depois que chamamos o método `assar()`, esse valor passa para `True`.

Ou seja, o estado do objeto mudou porque um de seus atributos foi alterado.

Esse conceito é importante porque os objetos não precisam permanecer iguais durante toda a execução do programa. Suas informações podem mudar conforme as ações realizadas.

---

## 9. Resumo

Para revisar o que vimos, vamos reunir os conceitos principais:

| Conceito     | O que significa?                              | Exemplo                     |
|--------------|-----------------------------------------------|-----------------------------|
| Classe       | O modelo utilizado para criar objetos         | `Biscoito`                  |
| Objeto       | Algo criado a partir de uma classe            | `biscoito1`                 |
| Atributo     | Uma característica ou informação              | `sabor`                     |
| Método       | Uma ação que o objeto pode realizar           | `assar()`                   |
| `__init__`   | Inicializa os dados do objeto                 | `def __init__(self, sabor)` |
| `self`       | Permite acessar os dados da própria instância | `self.sabor`                |
| Instanciação | O processo de criar um objeto                 | `Biscoito("Chocolate")`     |
| Estado       | Os valores atuais dos atributos               | `assado = True`             |

## Considerações finais

Aprender POO fica mais fácil quando relacionamos os conceitos com situações do dia a dia.

Com o exemplo dos biscoitos, vimos que uma classe funciona como um modelo, os objetos são criados a partir dela, os atributos guardam suas características e os métodos representam suas ações.

Esses conceitos são a base para entender como a Programação Orientada a Objetos funciona em Python.

O próximo passo é praticar: tente criar uma classe `Bolo`, `Pizza` ou `Carro` e aplique os mesmos conceitos. Assim, você vai perceber como eles funcionam em diferentes situações.
