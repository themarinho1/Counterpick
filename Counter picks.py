import unicodedata

def norm(s: str) -> str:
    # normaliza: minúsculas + remove acentos + tira espaços extras
    s = s.strip().lower()
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s

# Mapeamento: herói -> lista de counters recomendados
COUNTERS = {
    "abaddon": ["Shadow Demon", "Ancient Apparition"],  # SD auto-slow pós-disruption; AA nega sustain 
    "alchemist": ["Ancient Apparition", "Templar Assassin"],  # AA corta heal; TA nega burst com Refraction 
    "ancient apparition": ["Weaver"],  # time lapse/alta mobilidade 
    "anti-mage": ["Huskar", "Riki"],  # Huskar não depende de mana; Riki pressiona mid (menc.) 
    "arc warden": ["Broodmother", "Earthshaker"],  # múltiplas unidades e punem single-target 
    "axe": ["Timbersaw", "Queen of Pain"],  # Timbersaw ignora call/STR; QOP kites 
    "bane": ["Lycan"],  # zoo atropela durante grip/nightmare [attached_file:1]
    "batrider": ["Queen of Pain"],  # blink sai de sticky/firefly [attached_file:1]
    "beastmaster": ["Elder Titan"],  # abusa de unidades p/ dano [attached_file:1]
    "bloodseeker": ["Dawnbreaker"],  # Solar Guardian estraga pickoffs [attached_file:1]
    "bounty hunter": ["Slark"],  # purga track e prende [attached_file:1]
    "bristleback": ["Viper"],  # viper strike/counter ao sustain [attached_file:1]
    "broodmother": ["Earthshaker", "Grimstroke"],  # Echo com aranha swarm; burst do Grim [attached_file:1]
    "centaur warrunner": ["Underlord"],  # dano % consistente + Pit [attached_file:1]
    "chaos knight": ["Sand King", "Sven"],  # AOE mágico/limpa ilusões [attached_file:1]
    "chen": ["Winter Wyvern"],  # curse faz zoo bater nele [attached_file:1]
    "clinkz": ["Phantom Lancer"],  # sofre em AOE e vs ilusões [attached_file:1]
    "clockwerk": ["Huskar"],  # cogs não queimam mana do Huskar [attached_file:1]
    "crystal maiden": ["Rubick"],  # rouba spells e usa melhor [attached_file:1]
    "dark seer": ["Oracle"],  # purga Ion Shell em tudo [attached_file:1]
    "dark willow": ["Axe"],  # Call cancela Shadow Realm/Bedlam + Blademail [attached_file:1]
    "dawnbreaker": ["Nyx Assassin"],  # Carapace cancela ult globalmente [attached_file:1]
    "dazzle": ["Axe"],  # Culling ignora Grave [attached_file:1]
    "death prophet": ["Bloodseeker"],  # Rupture pune mobilidade do Siphon/Exorcism [attached_file:1]
    "disruptor": ["Pangolier"],  # rolagem ignora Glimpse/Static Storm [attached_file:1]
    "doom": ["Medusa"],  # Doom tem pouco efeito nela com Split Shot ligado [attached_file:1]
    "dragon knight": ["Viper"],  # abusa da lane e quebra resistência [attached_file:1]
    "drow ranger": ["Spirit Breaker"],  # desliga Marksmanship encostando [attached_file:1]
    "earth spirit": ["Bloodseeker"],  # Rupture impede rolar [attached_file:1]
    "earthshaker": ["Templar Assassin", "Axe"],  # Refraction nega combo; Axe chama ilusões/PL [attached_file:1]
    "elder titan": ["Lycan"],  # ET fica no backline e é alcançado [attached_file:1]
    "ember spirit": ["Slark"],  # prende e farma stacks [attached_file:1]
    "enchantress": ["Marcy"],  # Unleash ignora slow de attack speed [attached_file:1]
    "enigma": ["Silencer"],  # Global cancela Black Hole [attached_file:1]
    "faceless void": ["Naga Siren"],  # Song quebra Chrono/ilusões confundem [attached_file:1]
    "gyrocopter": ["Ancient Apparition"],  # AA nega Satanic mesmo stunado [attached_file:1]
    "hoodwink": ["Timbersaw"],  # remove árvores e persegue [attached_file:1]
    "huskar": ["Ancient Apparition"],  # AA é counter clássico [attached_file:1]
    "invoker": ["Riki"],  # pressão base stats/Cloud [attached_file:1]
    "io": ["Troll Warlord"],  # leash + dano contínuo; shard interação citada [attached_file:1]
    "jakiro": ["Rubick"],  # roubar Ice Path com cast point baixo [attached_file:1]
    "juggernaut": ["Riki"],  # Smoke Cloud força BKB de vergonha [attached_file:1]
    "keeper of the light": ["Lycan"],  # ignora slow, alcança backline [attached_file:1]
    "kunkka": ["Lifestealer"],  # Rage+sustain nas fases [attached_file:1]
    "legion commander": ["Wraith King"],  # Aghs nega ganho de dano da LC [attached_file:1]
    "leshrac": ["Queen of Pain"],  # blade mail/alto burst mágico nele [attached_file:1]
    "lich": ["Bristleback"],  # Chain Frost cai no late vs Bristle [attached_file:1]
    "lifestealer": ["Morphling"],  # HP baixo efetivo do Morph e punir Infest [attached_file:1]
    "lina": ["Axe"],  # call + tank a right-clicks [attached_file:1]
    "lion": ["Razor"],  # Eye of the Storm/Link continuam [attached_file:1]
    "lone druid": ["Pangolier"],  # rolando ignora o urso [attached_file:1]
    "luna": ["Underlord"],  # Pit + dano reduz Manta/ult [attached_file:1]
    "lycan": ["Necrophos"],  # Ghost + Reaper pune dive físico [attached_file:1]
    "magnus": ["Puck"],  # silence/leash/skewer punido [attached_file:1]
    "marci": ["Troll Warlord"],  # bate mais forte que manfight dela [attached_file:1]
    "mars": ["Lifestealer"],  # Rage ignora Arena; dano % ignora Bulwark [attached_file:1]
    "medusa": ["Anti-Mage"],  # counter histórico fortíssimo [attached_file:1]
    "meepo": ["Winter Wyvern"],  # Curse força auto-execução [attached_file:1]
    "mirana": ["Bounty Hunter"],  # visão via Track [attached_file:1]
    "monkey king": ["Muerta"],  # dano mágico imune a right-click [attached_file:1]
    "morphling": ["Rubick"],  # roubar Strength Morph [attached_file:1]
    "muerta": ["Anti-Mage"],  # corta ult com Mana Void e resiste mágica [attached_file:1]
    "naga siren": ["Sven"],  # limpa ilusões com poucos hits [attached_file:1]
    "natures prophet": ["Primal Beast"],  # rompe Sprout com Charge [attached_file:1]
    "necrophos": ["Ancient Apparition"],  # AA pune herói de heal [attached_file:1]
    "night stalker": ["Bloodseeker"],  # Rupture o faz sentar [attached_file:1]
    "nyx assassin": ["Slardar"],  # pouco mana p/ queimar, muito HP [attached_file:1]
    "ogre magi": ["Anti-Mage"],  # refletir multicast Fireblast [attached_file:1]
    "omniknight": ["Luna"],  # lida com Repel e GA [attached_file:1]
    "oracle": ["Ursa"],  # blink+bash deletam antes de salvar [attached_file:1]
    "outworld destroyer": ["Nyx Assassin"],  # explode OD com botão combo [attached_file:1]
    "pangolier": ["Bloodseeker"],  # Rupture anti-rolagem [attached_file:1]
    "phantom assassin": ["Axe"],  # call mata PA low-armor [attached_file:1]
    "phantom lancer": ["Axe", "Earthshaker"],  # call em ilusões; echo clássico [attached_file:1]
    "phoenix": ["Huskar"],  # supera -AS com Berserker [attached_file:1]
    "primal beast": ["Shadow Demon"],  # Disruption cancela ult/salva carry [attached_file:1]
    "puck": ["Night Stalker"],  # força early Force Staff e alcança [attached_file:1]
    "pudge": ["Monkey King"],  # sustenta na lane e pune cooldowns [attached_file:1]
    "pugna": ["Pudge"],  # Flesh Heap ignora Drain e vira alvo [attached_file:1]
    "queen of pain": ["Puck"],  # punida mid/late, força BKB cedo [attached_file:1]
    "razor": ["Bloodseeker"],  # Rupture quebra chase/Link [attached_file:1]
    "ringmaster": ["Slark"],  # Pounce prende durante Escape Act [attached_file:1]
    "riki": ["Bristleback"],  # backstab alimenta Bristle [attached_file:1]
    "sand king": ["Lifestealer"],  # Rage+Infest negam epi [attached_file:1]
    "shadow demon": ["Riki"],  # explode antes de reagir no Cloud [attached_file:1]
    "shadow shaman": ["Medusa"],  # Shard pune spell alvo e clica snakes [attached_file:1]
    "silencer": ["Abaddon"],  # Aphotic/ult removem debuffs [attached_file:1]
    "skywrath mage": ["Lycan"],  # ignora Concussive/slow, vira almoço [attached_file:1]
    "slardar": ["Chaos Knight"],  # CK explode fish sem muita armadura [attached_file:1]
    "slark": ["Bloodseeker"],  # corta regen baixo-HP e vira Ferrari 
    "snapfire": ["Nyx Assassin"],  # Carapace contra Mortimer Kisses
    "sniper": ["Storm Spirit"],  # nível 6 o destrói 
    "spectre": ["Abaddon"],  # alvos ruins com shield para o time 
    "spirit breaker": ["Clockwerk"],  # cogs queimam mana e hookshot mid-charge 
    "storm spirit": ["Anti-Mage"],  # mana punida/vision de jumps 
    "sven": ["Dragon Knight"],  # DK com ult kite/armadura 
    "techies": ["Templar Assassin"],  # Refraction limpa minas 
    "templar assassin": ["Dark Seer"],  # Ion Shell quebra refraction; Wall clona 
    "terrorblade": ["Dark Seer"],  # lane ruim vs Ion Shell 
    "tidehunter": ["Timbersaw"],  # reduz STR e ignora Ravage 
    "timbersaw": ["Bloodseeker"],  # Rupture é hard counter 
    "tinker": ["Medusa"],  # Shard: snake stuna/segue laser 
    "tiny": ["Lifestealer"],  # Rage vs burst, morde pedra 
    "treant protector": ["Timbersaw"],  # odeia árvores
    "troll warlord": ["Abaddon"],  # bate no Abaddon em ult e cura 
    "tusk": ["Dark Willow", "Rubick"],  # SR nega punch; Rubick ama Walrus Kick 
    "underlord": ["Rubick"],  # se auto-countera com roubos
    "undying": ["Medusa"],  # clica Tomb enquanto bate geral 
    "ursa": ["Razor"],  # Eye remove armadura e mata pós-Ult 
    "vengeful spirit": ["Phantom Lancer"],  # single-target perde vs ilusões 
    "venomancer": ["Slark"],  # Dark Pact tira Gale 
    "viper": ["Terrorblade"],  # Manta e ilusões punem 
    "visage": ["Winter Wyvern"],  # parent/child tragedy com Curse 
    "void spirit": ["Night Stalker"],  # pune caster móvel corpo-a-corpo 
    "warlock": ["Lycan"],  # imune a slow do Upheaval 
    "weaver": ["Faceless Void"],  # Chrono pune herói frágil 
    "windranger": ["Bane"],  # punida por TP+Bane setup 
    "winter wyvern": ["Skywrath Mage"],  # punir heal com ult 
    "witch doctor": ["Silencer"],  # Global anula Death Ward 
    "wraith king": ["Centaur Warrunner"],  # ignora esqueletos e WK não mata Centaur 
    "zeus": ["Ember Spirit"],  # Ember aceita todo o burst,
}

# aliases para melhorar UX (ex.: "wd" -> "witch doctor")
ALIASES = {
    "wd": "witch doctor",
    "bb": "bristleback",
    "es": "earthshaker",
    "ds": "dark seer",
    "sd": "shadow demon",
    "aa": "ancient apparition",
    "ls": "lifestealer",
    "ns": "night stalker",
    "sb": "spirit breaker",
    "pl": "phantom lancer",
    "pa": "phantom assassin",
    "ss": "storm spirit",
    "wr": "windranger",
    "qop": "queen of pain",
}

# índice normalizado para lookup rápido
INDEX = {}
for hero in COUNTERS:
    INDEX[norm(hero)] = hero
for k, v in ALIASES.items():
    INDEX[norm(k)] = v  # mapeia alias para o nome canônico

def get_counters(hero_name: str):
    key = norm(hero_name)
    if key in INDEX:
        canon = INDEX[key]
        return canon, COUNTERS[canon]
    # tentativa de aproximação simples (startswith)
    for k in INDEX:
        if key and k.startswith(key):
            canon = INDEX[k]
            return canon, COUNTERS.get(canon, [])
    return None, []

def main():
    while True:
        heroi = input("Heroi (ou 'sair'): ").strip()
        if heroi.lower() in ("sair", "exit", "quit"):
            break
        canon, counters = get_counters(heroi)
        if not canon:
            print("Não encontrado. Tente outro nome ou verifique acentos/alias.")
            continue
        if counters:
            print(f"Heroi: {canon} | Counters: {', '.join(counters)}")
        else:
            print(f"Heroi: {canon} | Counters: (sem mapeamento ainda)")

if __name__ == "__main__":
    main()
