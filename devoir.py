import string

def nombremots(texte):
    return len(texte.split(" "))

def occmots(texte):
    dic={}
    for mot in texte.split(" "):
        mot=mot.strip(string.punctuation).lower()
        dic[mot]=dic.get(mot,0)+1
    return dic

def longueurmoyen(text):
    mot=text.split(" ")
    longueur= [len(m) for m in mot]
    moyn = sum(longueur)/len(longueur)
    occ = occmots(text)
    occMax = max(occ.values())
    l = [k for k,v in occ.items() if v== occMax ]
    return l,occMax, moyn

def palindromes(t):
    mot=t.split(" ")
    p=[]
    for m in mot :
        if m==m[::-1] and len(m)>1:
            p.append(m)
    return p

def nbr_phrase(t):
    return len(t.split('.'))

def long_phrase(t):
    return [len(m) for m in t.split('.') if m.strip() != ""]

def ponctuation_utilisee(t):
    p=set()
    for c in t:
        if c in string.punctuation:
            p.add(c)
    return p

def mots_uniques(t):
    mots = []
    for m in t.split(" "):
        m = m.strip(string.punctuation).lower()
        mots.append(m)
    return set(mots)

def top10_mots(t):
    occ = occmots(t)
    sorted_occ = sorted(occ.items(), key=lambda x:x[1], reverse=True)
    return sorted_occ[:10]

def phrase_plus_longue(t):
    phrases = [p for p in t.split('.') if p.strip() != ""]
    max_len = 0
    phrase_max = ""
    for p in phrases:
        l = len(p.split())
        if l > max_len:
            max_len = l
            phrase_max = p
    return phrase_max

def diversite_vocabulaire(t):
    mots = [m.strip(string.punctuation).lower() for m in t.split(" ")]
    return len(set(mots))/len(mots)

with open('data.txt', 'rt') as file:
    data = file.read()
    nbmots = nombremots(data)
    print(f'nombre de mots est:{nbmots}')
    print("La frequence des mots est:", occmots(data))
    maxMots, maxOcc, moy = longueurmoyen(data)
    print(f"les mots les plus utilises sont {maxMots} utilise {maxOcc} fois")
    print("les palindrome qui existe dans le texte sont : ",palindromes(data))
    print("le nombre de phrase est ",nbr_phrase(data))
    print("la longueur des phrases est ",long_phrase(data))
    print("les ponctuations utilisees sont ",ponctuation_utilisee(data))
    print("les mots uniques sont ",mots_uniques(data))
    print("le top 10 des mots est ",top10_mots(data))
    print("la phrase la plus longue est :",phrase_plus_longue(data))
    print(f"la diversite du vocabulaire est : {diversite_vocabulaire(data)*100:.2f}%")
