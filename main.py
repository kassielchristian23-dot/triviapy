import html
import requests
import random

def fetch_trivia(dificuldade):
    url = f'https://opentdb.com/api.php?amount=5&difficulty={dificuldade}&type=multiple'
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()['results']
    else:
        return []

def fetch_tradutor(text):
    url = 'https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=auto&tl=pt-BR&q=' + html.unescape(text)
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()[0][0]
    return html.unescape(text)

print("Escolha a dificuldade:")
print("1 - easy\n2 - medium\n3 - hard")
op = input("Opção: ")

if op == "1": dif = "easy"
elif op == "2": dif = "medium"
elif op == "3": dif = "hard"
else: dif = "easy"

questions = fetch_trivia(dif)
score = 0

for question in questions:
    pergunta = html.unescape(question['question'])
    print("\nPergunta:", fetch_tradutor(pergunta))

    corret = html.unescape(question['correct_answer'])
    incorret = [html.unescape(i) for i in question['incorrect_answers']]
    opcoes = incorret + [corret]
    random.shuffle(opcoes)

    for i, opc in enumerate(opcoes, start=1):
        print(f"{i}. {fetch_tradutor(opc)}")

    resp = input("Sua resposta: ")

    try:
        if opcoes[int(resp)-1] == corret:
            print("✔ Correta!")
            score += 1
        else:
            print("✘ Errada! Resposta certa:", fetch_tradutor(corret))
    except:
        print("Resposta inválida.")

print("\nPlacar final:", score, "/", len(questions))
