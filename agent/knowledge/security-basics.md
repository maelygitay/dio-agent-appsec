# Fundamentos de Segurança da Informação

## Vulnerabilidade

Fraqueza em um sistema, aplicação ou configuração que pode ser explorada e causar danos.

## Ameaça

Qualquer circunstância ou agente capaz de provocar danos a um sistema ou informação.

## Risco

Combinação entre a probabilidade de ocorrência de um evento e o impacto que ele pode causar.

## Tríade CIA

### Confidencialidade
Garante que informações sejam acessadas somente por pessoas autorizadas.

### Integridade
Garante que informações permaneçam corretas e não sejam modificadas indevidamente.

### Disponibilidade
Garante que sistemas e informações estejam acessíveis quando necessários.

## Boas práticas de segurança

1. Utilizar senhas fortes.
2. Aplicar autenticação multifator.
3. Manter sistemas atualizados.
4. Utilizar consultas SQL parametrizadas.
5. Validar entradas de usuários.
6. Aplicar princípio do menor privilégio.
7. Realizar backups periódicos.
8. Monitorar registros de atividades.
9. Proteger informações sensíveis.
10. Realizar testes de segurança autorizados.

## SQL Injection

SQL Injection é uma vulnerabilidade que ocorre quando dados fornecidos pelo usuário são incorporados diretamente a uma consulta SQL.

### Exemplo vulnerável

```python
query = "SELECT * FROM users WHERE username = '" + username + "'"
```

### Exemplo corrigido

```python
cursor.execute(
    "SELECT * FROM users WHERE username = ?",
    (username,)
)
```

A parametrização impede que os valores recebidos sejam interpretados como parte da instrução SQL.

## Referências

- OWASP: https://owasp.org/
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK: https://attack.mitre.org/
