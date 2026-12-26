# Site Generator Python

Gerador interativo de páginas estáticas em Python, com execução em Windows, macOS, Linux e Termux (Android).

**Licença:** MIT · **Idioma da interface:** português · **Dependências:** biblioteca padrão do Python.

## O que faz

- Solicita nome do projeto, título, subtítulo e tema.
- Oferece temas escuro, claro, roxo e verde.
- Permite escolher seções: Sobre, Serviços, Contato, Newsletter e Depoimentos.
- Gera uma página HTML com estilos e JavaScript para edição e hospedagem estática.
- Tenta abrir o resultado no navegador; no Termux, oferece visualização por servidor HTTP local.

> **Atenção:** textos de serviços e depoimentos são conteúdo demonstrativo. Substitua-os antes de publicar. Formulários de contato e newsletter precisam de um backend ou serviço externo para receber dados de verdade.

## Início rápido

Requer Python 3.

```bash
git clone https://github.com/Mansonware/site-generator-python.git
cd site-generator-python
python criar_site.py
```

Responda às perguntas no terminal e confirme a geração. Para visualizar uma página gerada localmente, abra o HTML no navegador ou execute, na pasta que contém o arquivo:

```bash
python -m http.server 8000
```

Acesse `http://localhost:8000`.

### Android / Termux

```bash
pkg install python git
git clone https://github.com/Mansonware/site-generator-python.git
cd site-generator-python
python criar_site.py
```

Se a abertura automática falhar, use o servidor HTTP indicado acima.

## Limitações atuais

- Interface interativa; não há CLI não interativa documentada.
- Os modelos incluem conteúdo de exemplo, não dados reais de clientes.
- O projeto não fornece hospedagem, domínio, processamento de formulários ou autenticação.
- O funcionamento em diferentes plataformas depende do ambiente Python e navegador instalado.

## Contribuir

Issues e pull requests são bem-vindos. Para alterações de código, descreva o problema, forneça passos para reproduzir e teste a geração de um site antes de abrir o PR. Não inclua segredos, dados pessoais nem depoimentos inventados apresentados como reais.

## Licença

Distribuído sob a [licença MIT](LICENSE).
