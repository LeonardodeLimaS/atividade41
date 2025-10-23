# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234"). Mostre uma mensagem de erro a cada tentativa incorreta.

usuario = str(input("Digite aqui seu nome de usuário: "))
senha = 1234
senhadgt= int(input("Digite sua senha: "))

while senhadgt != senha:
    senhadgt = int(input("Erro! senha incorreta, tente novamente: "))
else:
    print("Login realizado com sucesso.")
    

        