# Fundamentos de segurança de aplicações

## Conceitos essenciais

- **Vulnerabilidade:** fraqueza em código, configuração, processo ou arquitetura que pode ser explorada.
- **Ameaça:** evento ou agente capaz de explorar uma vulnerabilidade.
- **Risco:** combinação entre impacto potencial e probabilidade de ocorrência.
- **Ativo:** dado, serviço ou capacidade cujo comprometimento gera perda.
- **Controle:** medida que previne, detecta, reduz ou responde a um risco.

## Tríade CIA

- **Confidentialidade:** garantir acesso à informação apenas para pessoas e sistemas autorizados.
- **Integridade:** impedir alteração não autorizada e preservar a exatidão dos dados.
- **Disponibilidade:** manter o serviço acessível para usuários autorizados quando necessário.

Uma vulnerabilidade pode afetar uma ou mais propriedades da tríade. Explique o impacto concreto em vez de usar apenas termos genéricos.

## Avaliação de risco

Use a mesma estrutura para comparar achados:

- **Impacto:** pequeno, moderado, alto ou crítico.
- **Probabilidade:** baixa, média, alta ou não confirmada.
- **Severidade:** baixa, média, alta, crítica ou inconclusiva.

Probabilidade deve considerar exposição, pré-condições, autenticação necessária e existência de controles. Não atribua probabilidade alta apenas porque a técnica é conhecida.

Severidade não é sinônimo de impacto. A severidade combina o impacto esperado com a probabilidade em contexto. Quando não houver dados suficientes, declare **inconclusiva**.

## Vulnerabilidade, ameaça e risco

Exemplo:

- vulnerabilidade: consulta SQL construída pela concatenação de entrada;
- ameaça: pessoa que controla o campo de usuário;
- risco: acesso não autorizado a contas e dados;
- confidencialidade: exposição de dados;
- integridade: alteração ou exclusão de registros;
- disponibilidade: indisponibilidade por consultas pesadas ou erros.

## Boas práticas

- validar entrada na fronteira da aplicação;
- usar consultas parametrizadas;
- aplicar autorização no servidor, inclusive em objetos e ações;
- aplicar escape conforme o contexto de saída;
- aplicar menor privilégio a usuários e serviços;
- separar ambientes e credenciais;
- não armazenar segredos em código ou logs;
- atualizar dependências com processo de verificação;
- registrar eventos relevantes sem dados sensíveis;
- tratar dados externos como não confiáveis;
- testar correções com casos positivos e negativos;
- preservar evidências em ambientes autorizados.

## Referências práticas

- CWE: catálogo de tipos de fraqueza.
- OWASP: riscos e controles relevantes a aplicações web.
- MITRE ATT&CK: catálogo de comportamentos adversários, útil para contextualizar sem ensinar dano.

Use referências para explicar o achado. Não confunda um catálogo com prova de exploração em um sistema específico.
