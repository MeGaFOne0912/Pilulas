def validarSenha (senha):
    if len(senha) < 8:
        return 'Senha Inválida, muito curta. '
    temNumero    = False
    temMaiuscula = False

    for c in senha:
        if c == ' ':
            return 'Senha Inválida, não pode conter espaços. '
        if c >= '0' and c <= '9':
            temNumero = True
        if c >= 'A' and c <= 'Z':
            temMaiuscula = True

    if not temNumero:
        return 'Senha inválida, não tem número. '
    if not temMaiuscula:
        return'Senha inválida, não tem letra maiúscula. '
    return 'Senha Válida'
senha = input('Digite senha: ')
print(validarSenha(senha))