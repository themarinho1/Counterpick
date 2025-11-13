# Dota 2: Item counter por herói
# Fonte principal: recomendações de item por herói do vídeo "An Item To Counter Every Hero In Dota 2" (2025) [web:2]
# Referências auxiliares para contexto de counters por item/herói: dota2counters.com e dotapicker (mapas de matchup) [web:18][web:11]

heroes = [
    "Abaddon", "Alchemist", "Ancient Apparition", "Anti-Mage", "Arc Warden", "Axe", "Bane", "Batrider",
    "Beastmaster", "Bloodseeker", "Bounty Hunter", "Brewmaster", "Bristleback", "Centaur Warrunner",
    "Chaos Knight", "Clockwerk", "Dawnbreaker", "Doom", "Dragon Knight", "Earth Spirit", "Earthshaker",
    "Elder Titan", "Huskar", "Kunkka", "Legion Commander", "Lifestealer", "Lycan", "Mars", "Night Stalker",
    "Ogre Magi", "Omniknight", "Phoenix", "Primal Beast", "Pudge", "Slardar", "Spirit Breaker", "Sven",
    "Tidehunter", "Timbersaw", "Tiny", "Treant Protector", "Anti-Mage", "Bloodseeker", "Bounty Hunter",
    "Broodmother", "Clinkz", "Drow Ranger", "Ember Spirit", "Faceless Void", "Gyrocopter", "Hoodwink",
    "Juggernaut", "Kez", "Lone Druid", "Luna", "Medusa", "Meepo", "Mirana", "Monkey King", "Morphling",
    "Naga Siren", "Phantom Assassin", "Phantom Lancer", "Razor", "Riki", "Shadow Fiend", "Slark", "Sniper",
    "Templar Assassin", "Terrorblade", "Troll Warlord", "Ursa", "Vengeful Spirit", "Viper", "Weaver",
    "Ancient Apparition", "Chen", "Crystal Maiden", "Dark Seer", "Dark Willow", "Disruptor", "Enchantress",
    "Grimstroke", "Invoker", "Jakiro", "Keeper of the Light", "Leshrac", "Lich", "Lina", "Lion", "Muerta",
    "Necrophos", "Oracle", "Outworld Destroyer", "Puck", "Pugna", "Queen of Pain", "Ringmaster", "Rubick",
    "Shadow Demon", "Shadow Shaman", "Silencer", "Skywrath Mage", "Storm Spirit", "Tinker", "Warlock",
    "Winter Wyvern", "Witch Doctor", "Zeus"
]

COUNTERS = {
    # A
    "Abaddon": ("Eul's Scepter of Divinity", "Cicla durante o Borrowed Time para 'gastar' a ultimate; Aphotic Shield é dispelável."),  # [web:2]
    "Alchemist": ("Spirit Vessel", "Anti-heal contra regen do Chemical Rage; alternativas: Shiva’s, Eye of Skadi."),  # [web:2]
    "Ancient Apparition": ("Blink Dagger", "Iniciar e abatê-lo antes do Ice Blast; herói frágil."),  # [web:2]
    "Anti-Mage": ("Magic Wand", "Garantir mana para 1-2 spells/escape vs Mana Break; útil na lane."),  # [web:2]
    "Arc Warden": ("Harpoon", "Puxa para dentro/fora do Magnetic Field; MKB também ajuda se for ranged."),  # [web:2]
    "Axe": ("Eul's Scepter of Divinity", "Cancela a chamada em área na iniciação e atrapalha o follow-up."),  # [web:2]
    # B
    "Bane": ("Lotus Orb", "Reflete e/ou dispela spells alvo-único; pode cancelar Fiend’s Grip no cast."),  # [web:2]
    "Batrider": ("Manta Style", "Dispel de Sticky Napalm e reduz setup para Lasso; melhor que BKB cedo."),  # [web:2]
    "Beastmaster": ("Mjollnir", "Ativo elimina summons/creeps domados durante o burst do Roar."),  # [web:2]
    "Bloodseeker": ("Town Portal Scroll", "Sem bash/stun, TP sai mesmo sob Rupture; atenção a Basher/Eul's dele."),  # [web:2]
    "Bounty Hunter": ("Dust of Appearance", "Revela e pune o spam de Track próximo."),  # [web:2]
    "Brewmaster": ("Manta Style", "Dificulta o foco correto durante Primal Split; bait de Tornado em ilusão."),  # [web:2]
    "Bristleback": ("Silver Edge", "Quebra passiva Back; grande queda de efetividade."),  # [web:2]
    "Broodmother": ("Mjollnir", "Ativo de choque pune aranhas quando te focam."),  # [web:2]
    "Centaur Warrunner": ("Satanic", "Sustenta vs retorno de dano e controla o burst inicial."),  # [web:2]
    "Chaos Knight": ("Battle Fury", "Damage cleave limpa ilusões rapidamente se sobreviver ao burst."),  # [web:2]
    "Chen": ("Dagon", "Finaliza creeps controlados por Chen; item ainda de nicho."),  # [web:2]
    "Clinkz": ("Boots of Travel", "Responde split-push e presença global de forma eficiente."),  # [web:2]
    "Clockwerk": ("Force Staff", "Sai de Cogs e ganha distância de Battery Assault."),  # [web:2]
    "Crystal Maiden": ("Satanic", "Sobrevive ao root/lento e sustenta durante Freezing Field."),  # [web:2]
    # D
    "Dark Seer": ("Eul's Scepter of Divinity", "Dispel em Surge e interrupção de Stomp/posicionamento."),  # [web:2]
    "Dark Willow": ("Blade Mail", "Ela se mata ao combar em Bedlam/terror; muito gananciosa em solo kill."),  # [web:2]
    "Dawnbreaker": ("Force Staff", "Tira do impacto do ulti e afasta após o martelo."),  # [web:2]
    "Dazzle": ("Glimmer Cape", "Clone (ultimate) não replica consumíveis; glimmer te salva mesmo com Dust no bot."),  # [web:2]
    "Death Prophet": ("Infused Raindrops", "Reduz enorme dano de Crypt Swarm cedo."),  # [web:2]
    "Disruptor": ("Black King Bar", "Única proteção confiável vs Glimpse/Static Storm, antes de Aghanim."),  # [web:2]
    "Doom": ("Linken's Sphere", "Bloqueia Doom; força o inimigo a gastar popper (Halberd/Force) antes."),  # [web:2]
    "Dragon Knight": ("Manta Style", "Dispel do debuff de dano e dodge em Stun no dragon form."),  # [web:2]
    "Drow Ranger": ("Assault Cuirass", "Armadura em área reduz forte dano físico e aura de precisão."),  # [web:2]
    # E
    "Earth Spirit": ("Black King Bar", "Dispels ajudam, mas ele ainda pode te chutar; BKB é seguro."),  # [web:2]
    "Earthshaker": ("Guardian Greaves", "Sustém o time após Echo; cura/dispell em área vital."),  # [web:2]
    "Elder Titan": ("Eul's Scepter of Divinity", "Interrompe Stomp e dispela o dano ganho do Spirit."),  # [web:2]
    "Ember Spirit": ("Orchid Malevolence", "Silêncio nega mobilidade e pune herói ágil frágil."),  # [web:2]
    "Enchantress": ("Silver Edge", "Quebra Untouchable e habilita burst físico."),  # [web:2]
    "Enigma": ("Aeon Disk", "Garante sobreviver a Black Hole quando não há cancelamento no time."),  # [web:2]
    # F-G-H
    "Faceless Void": ("Spirit Vessel", "Anti-heal/regen útil; contexto geral de anti-heal."),  # [web:18]
    "Grimstroke": ("Lotus Orb", "Reflete spells alvo-único e pode refletir Soulbind em momentos específicos."),  # [web:2]
    "Gyrocopter": ("Blade Mail", "Ativado durante Flak/Rocket Barrage devolve muito dano (2+ aliados)."),  # [web:2]
    "Hoodwink": ("Quelling Blade", "Corta árvore para negar Bushwhack e quebrar combo."),  # [web:2]
    "Huskar": ("Eye of Skadi", "Reduz heal/regen; alternativas: Shiva’s, Vessel."),  # [web:2]
    # I-L
    "Invoker": ("Force Staff", "Reposiciona e faz ele errar skillshots; controle de distância."),  # [web:2]
    "Io": ("Blink Dagger", "Pular no Io primeiro; prioridade de alvo com engage direto."),  # [web:2]
    "Jakiro": ("Black King Bar", "Late game: protege do combo Eul’s + Ice Path; inevitável."),  # [web:2]
    "Juggernaut": ("Shadow Blade", "Fica inalvejável durante Omnislash; não é dispelável por Nullifier."),  # [web:2]
    "Keeper of the Light": ("Glimmer Cape", "Resistência mágica e reposicionamento invisível fora do alcance."),  # [web:2]
    "Kunkka": ("Force Staff", "Tech: mash no retorno do X para ‘escapar’ antes do Torrent/boat."),  # [web:2]
    "Legion Commander": ("Eul's/Wind Waker", "Cicla LC (antes de Aghs) ou seu aliado durante Duel para negar dano."),  # [web:2]
    "Leshrac": ("Blade Mail", "Reflete grande parte do burst mágico quando ele mergulha."),  # [web:2]
    "Lich": ("Force Staff", "Delta-split no Chain Frost e reposiciona para evitar bounces."),  # [web:2]
    "Lifestealer": ("Hurricane Pike", "Cria distância para cortar sustain do Feast e kiteá-lo."),  # [web:2]
    "Lina": ("Glimmer Cape", "MR e invis para sobreviver ao burst inicial; reposiciona."),  # [web:2]
    "Lion": ("Magic Wand", "Cargas dão mana/vida para sobreviver e virar no pickoff."),  # [web:2]
    "Lone Druid": ("Harpoon", "Puxa o herói verdadeiro após o Roar para burstá-lo."),  # [web:2]
    "Luna": ("Crimson Guard", "Mitiga Glaives e right-clicks em pushes/defesas."),  # [web:2]
    "Lycan": ("Ghost Scepter", "Durante Shapeshift + TP, ele não consegue te finalizar sem raiz."),  # [web:2]
    # M
    "Magnus": ("Scythe of Vyse", "Pre-cast em Magnus antes do blink para negar RP."),  # [web:2]
    "Marci": ("Ghost Scepter", "Vai ‘fantasma’ para negar dano físico explosivo no pulo."),  # [web:2]
    "Mars": ("Black King Bar", "Sai da Arena e não é controlado por Spears/arena efeitos."),  # [web:2]
    "Medusa": ("Diffusal Blade", "Quebra mana com Diffusal/Disperser; controla escape."),  # [web:2]
    "Meepo": ("Basher", "Bash impede Poof e dá janela para eliminar uma unidade."),  # [web:2]
    "Mirana": ("Manta Style", "Dispel em Chains of AtoS e chance de ilusão ‘comer’ o Arrow."),  # [web:2]
    "Monkey King": ("Heaven's Halberd", "Nega stacks de Jingu e força erro no timing de Boundless."),  # [web:2]
    "Morphling": ("Eye of Skadi", "Heal-reduction agora afeta Morph; Shiva/Vessel também."),  # [web:2]
    "Muerta": ("Heaven's Halberd", "Meia duração do ulti passada sem dano quando silenciada/desarmada."),  # [web:2]
    # N-O
    "Naga Siren": ("Force Staff", "Sai do Ensnare alguns metros mais perto das torres."),  # [web:2]
    "Nature's Prophet": ("Quelling Blade", "Obrigatório para lidar com Sprout em qualquer posição."),  # [web:2]
    "Necrophos": ("Nullifier", "Nega Ghost Shroud/itens defensivos e corta healing."),  # [web:2]
    "Night Stalker": ("Black King Bar", "Útil vs silêncio persistente; Force Staff para sair do AoE."),  # [web:2]
    "Nyx Assassin": ("Sentry Wards", "Detecção constante para evitar pickoffs de Vendetta."),  # [web:2]
    "Ogre Magi": ("Lotus Orb", "Reflexo aplica multicast nele mesmo; dispela Bloodlust."),  # [web:2]
    "Omniknight": ("Dispel (Manta/Lotus)", "Repel/GA são dispeláveis; gerencie pure damage dele."),  # [web:2]
    "Oracle": ("Blink Dagger", "Inicie nele para forçar ulti em si mesmo ou morrer no start."),  # [web:2]
    "Outworld Destroyer": ("Heaven's Halberd", "Players evitam BKB; Halberd nega right-click timing."),  # [web:2]
    # P-Q-R
    "Pangolier": ("Assault Cuirass", "Só dano físico; armadura em área reduz impacto do rolê."),  # [web:2]
    "Phantom Assassin": ("Monkey King Bar", "True strike vs evasion é mandatório."),  # [web:2]
    "Phantom Lancer": ("Mjollnir", "Ativo limpa ilusões e pune foco; bom mesmo após nerfs antigos."),  # [web:2]
    "Phoenix": ("Force Staff", "Sai da área do Supernova quando não consegue bater no ovo."),  # [web:2]
    "Primal Beast": ("Eul's Scepter of Divinity", "Cicla no Trample/Charge/Ult, ignorando status resistance."),  # [web:2]
    "Puck": ("Orchid Malevolence", "Força Puck a item defensivo cedo (Eul’s) e reduz kill threat."),  # [web:2]
    "Pudge": ("Hurricane Pike", "Tech: puxe-o durante o travel do Hook para inverter o all-in."),  # [web:2]
    "Pugna": ("Nullifier", "Dispela Decrepify no alvo para poder acertar físico."),  # [web:2]
    "Queen of Pain": ("Orchid Malevolence", "Força QoP a Eul’s cedo, atrasando pico de dano."),  # [web:2]
    "Razor": ("Hurricane Pike", "Desgruda do Static Link e o empurra para fora."),  # [web:2]
    "Riki": ("Sentry Wards", "Detecção é superior a Dust no very late (dispela Tricks)."),  # [web:2]
    "Ringmaster": ("Nullifier", "Dispela Escape Act; corta truques defensivos."),  # [web:2]
    "Rubick": ("Observer Wards", "Visão para iniciar nele e gerenciar rubos em teamfights."),  # [web:2]
    # S
    "Sand King": ("Pipe of Insight", "Mitiga burst do Epicenter e resistência mágica em time."),  # [web:2]
    "Shadow Demon": ("Satanic", "Durante ulti, bater nas próprias ilusões sustenta; Satanic não é dispelado."),  # [web:2]
    "Shadow Fiend": ("Assault Cuirass", "Reduz efeito do Presence of the Dark Lord e right-clicks."),  # [web:2]
    "Shadow Shaman": ("Sange and Yasha", "Status resistance reduz duração de cadeia de disables."),  # [web:2]
    "Silencer": ("Manta Style", "Dispel do Global e ilusões para bater nele."),  # [web:2]
    "Skywrath Mage": ("Force Staff", "Melhor que Glimmer vs Mystic Flare; reposiciona o alvo."),  # [web:2]
    "Slardar": ("Eul's Scepter of Divinity", "Pré-cast nega blink; dispel em Sprint e kite."),  # [web:2]
    "Slark": ("Glimmer Cape", "Como Forcestaff foi nerfado vs Leash, Glimmer ganha valor."),  # [web:2]
    "Snapfire": ("Infused Raindrops", "Mitiga burst do ‘shotgun’ cedo."),  # [web:2]
    "Sniper": ("Smoke of Deceit", "Interrompe Assassinate no alvo fumado; tech útil."),  # [web:2]
    "Spectre": ("Eul's Scepter of Divinity", "Cicla Spectre/si após Haunt para desarticular foco."),  # [web:2]
    "Spirit Breaker": ("Eul's Scepter of Divinity", "Cancela Charge e dispela Bulldoze para punir."),  # [web:2]
    "Storm Spirit": ("Orchid Malevolence", "Força BKB cedo e reduz sua pressão no mapa."),  # [web:2]
    "Sven": ("Aeon Disk", "Protege do burst inicial; cuidado com cleave ainda ativo."),  # [web:2]
    "Techies": ("Pipe of Insight", "Mitiga minas e spam mágico; reduz dano do suicídio."),  # [web:2]
    "Templar Assassin": ("Heaven's Halberd", "Desarma herói ranged por 5s; nega janela de Meld."),  # [web:2]
    "Terrorblade": ("Smoke + Ganks", "TB pré-Manta é vulnerável; punir antes do power spike."),  # [web:2]
    "Tidehunter": ("Silver Edge", "Quebra Kraken Shell/Facet de block; facilita matar o tank."),  # [web:2]
    "Timbersaw": ("Spirit Vessel", "Dano %HP e anti-heal comem a barreira do Aghanim."),  # [web:2]
    "Tinker": ("Nullifier", "Dispela shield para impedir blink ‘livre’ e finalizar no catch."),  # [web:2]
    "Tiny": ("Satanic", "Sustenta após o burst mágico e vence no right-click prolongado."),  # [web:2]
    "Treant Protector": ("Manta Style", "Dispel de Leech Seed e Overgrowth com um botão."),  # [web:2]
    "Troll Warlord": ("Eul's Scepter of Divinity", "Cicla durante Battle Trance; mesmo com BKB, use em si."),  # [web:2]
    "Tusk": ("Force Staff", "Snowball dive punido ao se auto-empurrar para as torres."),  # [web:2]
    "Underlord": ("Pipe of Insight", "Mitiga dano mágico de Firestorm e push em área."),  # [web:2]
    "Undying": ("Crimson Guard", "Reduz dano dos zombies e facilita derrubar Tombstone."),  # [web:2]
    "Ursa": ("Eul's Scepter of Divinity", "Ignora status resistance do Enrage e faz Ursa ‘rodar’ o ulti no ar."),  # [web:2]
    "Vengeful Spirit": ("Linken's Sphere", "Nega swap e o escudo de dano derivado do ulti."),  # [web:2]
    "Venomancer": ("Lotus Orb", "Dispel em DoTs; refletir Poison Nova é hilário e eficaz."),  # [web:2]
    "Viper": ("Manta Style", "Manta ‘apaga’ o projétil do Viper Strike no ar."),  # [web:2]
    "Visage": ("Crimson Guard", "Mitiga enorme parte do dano físico dos familiars."),  # [web:2]
    "Void Spirit": ("Orchid Malevolence", "Mesmo padrão dos spirits: cortar mobilidade com silêncio."),  # [web:2]
    "Warlock": ("Lotus Orb", "Punir miscasts de Fatal Bonds; chance de alto impacto psicológico."),  # [web:2]
    "Weaver": ("Orchid Malevolence", "Força item defensivo cedo e atrasa power spikes."),  # [web:2]
    "Windranger": ("Blade Mail", "Devolve dano letal durante Focus Fire; impossível recuar a tempo."),  # [web:2]
    "Winter Wyvern": ("Blink Dagger", "Iniciar nela para evitar Winter’s Curse multi-alvo."),  # [web:2]
    "Witch Doctor": ("Ghost Scepter", "Death Ward tem alta acurácia e dano físico/puro; Ghost te salva."),  # [web:2]
    "Wraith King": ("Glimmer Cape", "Escapa do foco e confunde skellies/WD sem detection."),  # [web:2]
    "Zeus": ("Pipe of Insight", "Resistência mágica em área contra spam de nuke global."),  # [web:2]
}

def counter_do_heroi(nome_heroi: str) -> str:
    key = nome_heroi.strip()
    if key in COUNTERS:
        item, motivo = COUNTERS[key]
        return f"Contra {key}: {item} — {motivo}"
    # Sugestão básica se não estiver mapeado:
    return ("Herói não mapeado. Sugestões gerais: "
            "• BKB contra silêncios/controle mágico; "
            "• Lotus/Manta para dispels; "
            "• Linken’s contra ultimate alvo-único; "
            "• Orchid/Hex contra heróis muito móveis; "
            "• Silver Edge para quebrar passivas; "
            "• Pipe/Crimson para reduzir dano mágico/físico em área. ")

if __name__ == "__main__":
    print("Digite o nome do herói (ex.: Juggernaut):")
    nome = input("> ").strip()
    print(counter_do_heroi(nome))
