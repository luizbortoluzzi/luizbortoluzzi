<p><img src="./assets/profile.svg" width="100%" alt="Luiz Bortoluzzi. Backend, architecture and legacy migrations."></p>

I'm a backend-leaning full stack engineer in Brazil, with 8+ years on banking, ERP and environmental systems. Most of that work is on software that was already in production when I arrived, so I care about data models, module boundaries and getting changes out without breaking things.

[LinkedIn](https://linkedin.com/in/luizbortoluzzi) · [Email](mailto:luizbortoluzzi@gmail.com) · [bytesix.tech](https://bytesix.tech)

## Architecture: replacing a PHP monolith

ISAM is an environmental monitoring system used by hydroelectric companies for regulatory compliance. I worked on the legacy code first, then led the team and designed its replacement at the University of Caxias do Sul.

<p align="center"><img src="./assets/architecture.svg" width="100%" alt="Before: jQuery and OpenLayers, a PHP monolith with Smarty templates, PostgreSQL with PostGIS. After: React and OpenLayers, NestJS modules in TypeScript with a GraphQL API, and a redesigned PostgreSQL and PostGIS model."></p>

- **Backend:** modular NestJS and TypeScript, exposed to the front end through a GraphQL API.
- **Data:** redesigned and documented the relational and spatial model in PostgreSQL/PostGIS.
- **Delivery:** Docker images and GitHub Actions pipelines.

## Production: banking at UST

Four years on applications within the Q2 Digital Banking ecosystem, used by 450+ US financial institutions. This code is private, so here is the scope:

- Python backend extensions for financial transaction workflows.
- Contributions to the migration from Windows Server to Linux production clusters.
- Operational automation in Bash and Python, and front-end tests in Cypress.
- Node.js, GraphQL, Angular and MongoDB features for AnthemIQ, a real estate platform.

## Code you can read

### [Three-address code generator](https://github.com/luizbortoluzzi/tree-address-code) · C++

A small compiler front end: hand-written lexer and recursive-descent parser, AST, symbol table, and intermediate code generation. University compilers coursework.

<table align="center">
<tr><th>Input</th><th>Output</th></tr>
<tr><td>

```c
while (i < 10)
{
    sum = sum + v[i] * 2;
    i = i + 1;
}
```

</td><td>

```asm
L1:
    t1 = i < 10
    ifFalse t1 goto L2
    t4 = v[i]
    t3 = t4 * 2
    t2 = sum + t3
    sum = t2
    t5 = i + 1
    i = t5
    goto L1
L2:
```

</td></tr>
</table>

### More

| Repository | What it does |
|---|---|
| [prewitt-openmp](https://github.com/luizbortoluzzi/prewitt-openmp) | Prewitt edge detection in C. Reads and writes BMP directly and splits the image rows across threads with OpenMP. |
| [parser-declaration-c](https://github.com/luizbortoluzzi/parser-declaration-c) | Hand-written tokenizer and parser for C declarations, including arrays and structs, with a symbol table. |
| [This profile](https://github.com/luizbortoluzzi/luizbortoluzzi/blob/main/scripts/activity.py) | A dependency-free Python script queries the GitHub GraphQL API and redraws the chart below every day, using GitHub Actions. |

## Stack

| | |
|---|---|
| **Backend** | Node.js, TypeScript, NestJS, Python, Django, GraphQL |
| **Front end** | React, Angular, OpenLayers |
| **Data** | PostgreSQL, PostGIS, MongoDB |
| **Delivery** | Docker, Linux, Bash, GitHub Actions, Cypress |
| **Studying** | LLM integrations, RAG, agents and MCP, in a postgraduate program in software engineering and AI |

<img src="./assets/activity.svg" width="100%" alt="GitHub contributions in the last year, one bar per week. Updated daily.">
