"""
Gen 1 Pokémon Dataset
Each Pokémon has a rich text profile covering:
- Role/archetype
- Stats personality (speed, bulk, offense, defense)
- Playstyle description
- Type coverage
- Strengths and weaknesses
"""

POKEMON_PROFILES = {
    "Bulbasaur": {
        "id": 1, "types": ["Grass", "Poison"],
        "profile": """Bulbasaur is a defensive and strategic starter that excels at wearing down opponents over time. 
        It uses status moves like Sleep Powder and Leech Seed to control the battlefield. 
        Bulbasaur is a tanky, supportive Pokémon that provides passive damage and recovery. 
        It is ideal for players who prefer a slow, calculated, and methodical playstyle. 
        It handles Water and Rock types well but struggles against Fire, Ice, and Psychic types. 
        Great for beginners who want a forgiving and resilient team anchor."""
    },
    "Ivysaur": {
        "id": 2, "types": ["Grass", "Poison"],
        "profile": """Ivysaur is a balanced mid-stage Pokémon combining decent offense with solid support capabilities. 
        It can use Razor Leaf, Sleep Powder, and Leech Seed effectively. 
        Ivysaur is a reliable pivot that can support teammates while dealing meaningful damage. 
        It suits methodical players who want both offensive pressure and utility. 
        Performs well against Water, Ground, and Rock types."""
    },
    "Venusaur": {
        "id": 3, "types": ["Grass", "Poison"],
        "profile": """Venusaur is the fully evolved form of Bulbasaur and serves as a powerful status-based wall. 
        It has excellent special stats and uses Sleep Powder, Leech Seed, and Razor Leaf to dominate. 
        Venusaur is a bulky tank and status spreader that can stall out entire teams. 
        It is perfect for defensive, strategic players who want to control the pace of battle. 
        Strong against Water, Ground, and Rock but weak to Fire, Ice, Flying, and Psychic."""
    },
    "Charmander": {
        "id": 4, "types": ["Fire"],
        "profile": """Charmander is a glass cannon fire-type starter that rewards aggressive offensive play. 
        It hits hard with Ember and eventually Flamethrower but has low bulk and defensive fragility. 
        Charmander is an attacker that rewards prediction and smart switching. 
        Best for players who enjoy high-risk, high-reward fast-paced battling. 
        Effective against Grass, Bug, and Ice types but vulnerable to Water, Rock, and Ground."""
    },
    "Charmeleon": {
        "id": 5, "types": ["Fire"],
        "profile": """Charmeleon is an aggressive mid-stage fire attacker with growing power. 
        It uses Flamethrower and Slash for consistent damage. 
        Charmeleon suits offensive players who want a reliable fire attacker mid-game. 
        Struggles against Water and Rock types but excels against Grass and Ice."""
    },
    "Charizard": {
        "id": 6, "types": ["Fire", "Flying"],
        "profile": """Charizard is one of the most iconic offensive powerhouses in Gen 1. 
        It combines Fire and Flying coverage with high Special and Speed stats. 
        Charizard is a fast sweeper that can obliterate teams with Flamethrower and Fire Blast. 
        It suits aggressive, offensive players who love speed and raw power. 
        Excellent against Grass, Bug, Ice, and Fighting but has a dangerous 4x weakness to Rock."""
    },
    "Squirtle": {
        "id": 7, "types": ["Water"],
        "profile": """Squirtle is a defensive water starter with solid bulk and reliable offense. 
        It uses Surf and Blizzard for coverage while tanking hits effectively. 
        Squirtle is a bulky attacker suited for players who want defense and steady damage. 
        Strong against Fire, Ground, and Rock types but weak to Grass and Electric."""
    },
    "Wartortle": {
        "id": 8, "types": ["Water"],
        "profile": """Wartortle is a balanced water Pokémon combining improved bulk and solid water-type offense. 
        It handles fire and rock types well and provides good mid-game support. 
        Suitable for balanced players who want reliability and consistent pressure."""
    },
    "Blastoise": {
        "id": 9, "types": ["Water"],
        "profile": """Blastoise is a defensive titan and one of the best bulky water types in Gen 1. 
        It has excellent Defense and Special stats making it incredibly hard to take down. 
        Blastoise uses Surf and Blizzard for wide coverage and acts as a reliable wall. 
        Best for defensive players who want a sturdy, long-lasting anchor for their team. 
        Weak to Grass and Electric but resists Fire, Water, Ice, and Steel."""
    },
    "Caterpie": {
        "id": 10, "types": ["Bug"],
        "profile": """Caterpie is a fragile early-game Bug type with almost no combat utility. 
        It is a weak, passive Pokémon used primarily as an evolution stepping stone. 
        Not recommended for competitive or serious team building due to very low stats."""
    },
    "Metapod": {
        "id": 11, "types": ["Bug"],
        "profile": """Metapod only knows Harden and has no offensive capability. 
        It is purely a transitional form with minimal battle utility. 
        Avoid using in any serious battle scenario."""
    },
    "Butterfree": {
        "id": 12, "types": ["Bug", "Flying"],
        "profile": """Butterfree is a surprisingly useful support Pokémon in Gen 1 thanks to Sleep Powder and Stun Spore. 
        It can cripple opposing Pokémon with status conditions and use Psychic for offense. 
        Butterfree is a status spreader and utility Pokémon for players who like disruption and control. 
        It is fast enough to outspeed many threats and apply sleep before taking damage. 
        Weak to Fire, Rock, Electric, and Ice but useful in early-game scenarios."""
    },
    "Weedle": {
        "id": 13, "types": ["Bug", "Poison"],
        "profile": """Weedle is a weak early-game Bug Poison type used only as an evolution stepping stone. 
        It has negligible battle utility and very low stats across the board."""
    },
    "Kakuna": {
        "id": 14, "types": ["Bug", "Poison"],
        "profile": """Kakuna is a transitional form with almost no battle utility similar to Metapod. 
        It can use Harden but otherwise contributes nothing in battle."""
    },
    "Beedrill": {
        "id": 15, "types": ["Bug", "Poison"],
        "profile": """Beedrill is a fast but frail physical attacker with decent Attack and Speed. 
        It uses Twin Needle and Poison Sting for Poison-type damage. 
        Beedrill is a niche offensive Pokémon for players who want a fast Bug type with poison utility. 
        Very fragile and struggles against Psychic, Fire, Flying, and Rock types."""
    },
    "Pidgey": {
        "id": 16, "types": ["Normal", "Flying"],
        "profile": """Pidgey is a weak early-game Normal Flying type used mostly as an HM slave. 
        It evolves into more useful forms but on its own has limited combat value."""
    },
    "Pidgeotto": {
        "id": 17, "types": ["Normal", "Flying"],
        "profile": """Pidgeotto is a moderate Normal Flying type with decent Speed and access to Wing Attack. 
        It provides Flying-type coverage and is useful in mid-game scenarios against Bug and Grass types."""
    },
    "Pidgeot": {
        "id": 18, "types": ["Normal", "Flying"],
        "profile": """Pidgeot is a fast Normal Flying type with one of the highest Speed stats in Gen 1 Normal types. 
        It uses Wing Attack and Quick Attack effectively and can serve as a fast utility sweeper. 
        Good for offensive players who need a speedy Flying type with broad Normal coverage. 
        Weak to Electric, Ice, and Rock."""
    },
    "Rattata": {
        "id": 19, "types": ["Normal"],
        "profile": """Rattata is a fragile but fast Normal type with limited competitive utility. 
        It has low stats but can learn Super Fang and Hyper Fang for some niche use."""
    },
    "Raticate": {
        "id": 20, "types": ["Normal"],
        "profile": """Raticate is a fast Normal type with decent Attack and access to Super Fang which halves HP. 
        It can be a niche pick for players who want a fast physical attacker with consistent pressure. 
        Fragile but surprisingly annoying with the right moveset."""
    },
    "Spearow": {
        "id": 21, "types": ["Normal", "Flying"],
        "profile": """Spearow is a fast but frail early Flying type. 
        It has limited utility but decent Speed and access to Drill Peck."""
    },
    "Fearow": {
        "id": 22, "types": ["Normal", "Flying"],
        "profile": """Fearow is a fast and hard-hitting Flying type with excellent Speed and Attack. 
        It uses Drill Peck as its primary move and can act as a speedy physical sweeper. 
        Great for aggressive offensive players who need a reliable Flying attacker. 
        Weak to Electric, Ice, and Rock."""
    },
    "Ekans": {
        "id": 23, "types": ["Poison"],
        "profile": """Ekans is a Poison type with low stats and limited competitive use. 
        It can inflict poison and wrap opponents but struggles in serious battles."""
    },
    "Arbok": {
        "id": 24, "types": ["Poison"],
        "profile": """Arbok is a Poison type with decent Attack that uses Glare for paralysis and Wrap for trapping. 
        It is a niche pick for players who enjoy status and trapping strategies. 
        Limited by its low stats compared to better Poison types like Gengar."""
    },
    "Pikachu": {
        "id": 25, "types": ["Electric"],
        "profile": """Pikachu is a fast but fragile Electric type with high Speed and decent Special stats. 
        It uses Thunderbolt and Thunder for powerful Electric damage and can paralyze foes with Thunder Wave. 
        Pikachu is a fast offensive Electric attacker best for aggressive players who want speed. 
        Iconic and effective against Water and Flying types but fragile against Ground which is immune to Electric."""
    },
    "Raichu": {
        "id": 26, "types": ["Electric"],
        "profile": """Raichu is the evolved form of Pikachu with higher stats across the board. 
        It is a fast and powerful Electric attacker with Thunderbolt and Thunder. 
        Raichu suits aggressive offensive players who want a reliable fast Electric sweeper. 
        Excellent against Water and Flying types. Ground types are completely immune to its attacks."""
    },
    "Sandshrew": {
        "id": 27, "types": ["Ground"],
        "profile": """Sandshrew is a defensive Ground type with high Defense and access to Slash and Earthquake. 
        It is a tanky physical attacker suited for players who want a reliable Ground type wall. 
        Effective against Electric, Fire, Poison, and Rock types."""
    },
    "Sandslash": {
        "id": 28, "types": ["Ground"],
        "profile": """Sandslash is a powerful physical Ground type with excellent Defense and Attack. 
        It uses Earthquake and Slash as its primary moves and can take hits well. 
        Sandslash is a bulky physical sweeper ideal for players who want a tanky Ground attacker. 
        Strong against Electric, Fire, and Rock but weak to Water, Grass, and Ice."""
    },
    "Nidoran-F": {
        "id": 29, "types": ["Poison"],
        "profile": """Nidoran Female is a Poison type with moderate stats that evolves into the powerful Nidoqueen. 
        It has access to Poison Sting and Double Kick for early-game coverage."""
    },
    "Nidorina": {
        "id": 30, "types": ["Poison"],
        "profile": """Nidorina is a mid-stage Poison type that serves as a transition to the powerful Nidoqueen. 
        It has decent bulk and can use a variety of moves."""
    },
    "Nidoqueen": {
        "id": 31, "types": ["Poison", "Ground"],
        "profile": """Nidoqueen is a bulky dual Poison Ground type with great mixed bulk and wide move coverage. 
        It uses Earthquake, Blizzard, Thunderbolt, and Fire Blast for exceptional type coverage. 
        Nidoqueen is a tanky mixed attacker suited for players who want a versatile defensive powerhouse. 
        Excellent coverage against many types and hard to take down due to high HP and Defense."""
    },
    "Nidoran-M": {
        "id": 32, "types": ["Poison"],
        "profile": """Nidoran Male is a Poison type that evolves into the offensive powerhouse Nidoking. 
        It has slightly higher Attack than its female counterpart."""
    },
    "Nidorino": {
        "id": 33, "types": ["Poison"],
        "profile": """Nidorino is a mid-stage evolution of Nidoran Male that transitions into Nidoking. 
        It has moderate offensive stats and access to Horn Attack and Poison Sting."""
    },
    "Nidoking": {
        "id": 34, "types": ["Poison", "Ground"],
        "profile": """Nidoking is an offensive powerhouse with an incredible learnset and high Attack and Special. 
        It can learn Earthquake, Thunderbolt, Blizzard, Fire Blast, and many other coverage moves. 
        Nidoking is a diverse and hard-hitting mixed sweeper that can destroy almost any team. 
        Perfect for offensive players who want maximum type coverage and raw power. 
        One of the best Pokémon in Gen 1 for competitive use."""
    },
    "Clefairy": {
        "id": 35, "types": ["Normal"],
        "profile": """Clefairy is a Normal type with decent Special and access to support moves like Minimize and Metronome. 
        It is a fun and unpredictable Pokémon for casual players who enjoy variety."""
    },
    "Clefable": {
        "id": 36, "types": ["Normal"],
        "profile": """Clefable is a bulky Normal type with high HP and Special stats. 
        It can use Minimize for evasion stalling and has broad move coverage. 
        Clefable is a defensive utility Pokémon for players who want a tanky Normal type with support options. 
        Weak only to Fighting types."""
    },
    "Vulpix": {
        "id": 37, "types": ["Fire"],
        "profile": """Vulpix is a fast Fire type with access to Flamethrower and Confuse Ray. 
        It is a moderate attacker with some utility through confusion and evasion lowering. 
        Best used as an intermediate Fire attacker before evolving."""
    },
    "Ninetales": {
        "id": 38, "types": ["Fire"],
        "profile": """Ninetales is a fast and elegant Fire type with high Speed and decent Special stats. 
        It uses Flamethrower and Fire Blast for strong fire damage and can confuse opponents. 
        Ninetales is a fast Fire sweeper for offensive players who want speed and style. 
        Weak to Water, Ground, and Rock."""
    },
    "Jigglypuff": {
        "id": 39, "types": ["Normal"],
        "profile": """Jigglypuff has the highest HP of all Normal types in Gen 1 but very low defenses. 
        It uses Sing to put opponents to sleep and can stall with Rest and Disable. 
        Jigglypuff is a sleep-inducing stall Pokémon for players who enjoy disruption and attrition. 
        Fun but fragile and easily taken out by strong physical attackers."""
    },
    "Wigglytuff": {
        "id": 40, "types": ["Normal"],
        "profile": """Wigglytuff has massive HP and decent Special stats making it a surprisingly bulky Normal type. 
        It uses Blizzard and Thunderbolt for coverage alongside Sing for sleep utility. 
        Wigglytuff is a bulky Normal type attacker with sleep utility suited for defensive players. 
        Weak only to Fighting types."""
    },
    "Zubat": {
        "id": 41, "types": ["Poison", "Flying"],
        "profile": """Zubat is a weak early-game Poison Flying type that annoys with Supersonic and Leech Life. 
        It has very low stats and is mostly a nuisance in caves."""
    },
    "Golbat": {
        "id": 42, "types": ["Poison", "Flying"],
        "profile": """Golbat is a better Poison Flying type with access to Wing Attack and Screech. 
        It uses Leech Life and Confuse Ray to annoy opponents. 
        Niche utility but generally outclassed by stronger Poison and Flying types."""
    },
    "Oddish": {
        "id": 43, "types": ["Grass", "Poison"],
        "profile": """Oddish is a Grass Poison type that uses Sleep Powder, Stun Spore, and Absorb for support. 
        It evolves into the powerful Vileplume and is good at spreading status conditions."""
    },
    "Gloom": {
        "id": 44, "types": ["Grass", "Poison"],
        "profile": """Gloom is a mid-stage Grass Poison type with improved stats and access to Petal Dance and Sleep Powder. 
        It provides decent status and offensive capabilities."""
    },
    "Vileplume": {
        "id": 45, "types": ["Grass", "Poison"],
        "profile": """Vileplume is a powerful Grass Poison type with high Special and access to Sleep Powder, Stun Spore, and Petal Dance. 
        It is a strong status-spreader and attacker for players who want a hard-hitting Grass type with disruption. 
        Effective against Water, Ground, and Rock types."""
    },
    "Paras": {
        "id": 46, "types": ["Bug", "Grass"],
        "profile": """Paras is a Bug Grass type with access to Spore the most accurate sleep move in the game. 
        It is extremely fragile but Spore makes it uniquely useful for catching Pokémon or supporting teams. 
        A niche pick for players who prioritize sleep utility above all else."""
    },
    "Parasect": {
        "id": 47, "types": ["Bug", "Grass"],
        "profile": """Parasect has access to Spore, the only 100-accuracy sleep move, making it a unique support Pokémon. 
        Despite low stats and many weaknesses, Spore alone makes it relevant in specific strategies. 
        Best for players who want guaranteed sleep and don't mind sacrificing battle durability."""
    },
    "Venonat": {
        "id": 48, "types": ["Bug", "Poison"],
        "profile": """Venonat is a Bug Poison type that can use Sleep Powder and Psychic for disruption. 
        It is mostly a transitional form to Venomoth but has some utility through status moves."""
    },
    "Venomoth": {
        "id": 49, "types": ["Bug", "Poison"],
        "profile": """Venomoth is a fast Bug Poison type with access to Sleep Powder, Psychic, and Stun Spore. 
        It is a fast status spreader that can cripple teams quickly. 
        Venomoth suits players who want a speedy disruptor that can spread status and attack with Psychic. 
        Fragile but faster than most opponents."""
    },
    "Diglett": {
        "id": 50, "types": ["Ground"],
        "profile": """Diglett has one of the highest Speed stats in Gen 1 but extremely low HP and bulk. 
        It uses Earthquake and Slash effectively and has Arena Trap in later gens. 
        Diglett is a hyper-fast but extremely fragile Ground attacker. 
        A glass cannon Ground type for players who want maximum speed."""
    },
    "Dugtrio": {
        "id": 51, "types": ["Ground"],
        "profile": """Dugtrio is one of the fastest Pokémon in Gen 1 with very high Speed and decent Attack. 
        It uses Earthquake as a powerful STAB move and Slash for coverage. 
        Dugtrio is a lightning-fast Ground sweeper that can revenge kill many threats. 
        Very fragile but incredibly fast. Perfect for hit-and-run aggressive players."""
    },
    "Meowth": {
        "id": 52, "types": ["Normal"],
        "profile": """Meowth is a fast Normal type with Pay Day for coin collecting. 
        It has limited battle utility but decent Speed. Mostly used for the Pay Day move."""
    },
    "Persian": {
        "id": 53, "types": ["Normal"],
        "profile": """Persian is a fast Normal type with high Speed and access to Slash with a high critical hit ratio. 
        It uses Slash, Thunderbolt, and Bubble Beam for coverage. 
        Persian is a fast physical attacker with broad coverage for offensive players who want speed. 
        Outclassed by stronger attackers but viable for its Speed tier."""
    },
    "Psyduck": {
        "id": 54, "types": ["Water"],
        "profile": """Psyduck is a Water type with decent Special stats and access to Amnesia and Psychic. 
        It can become a powerful Special sweeper after Amnesia boosts. 
        Interesting pick for players who enjoy setup sweeping with Water Psychic coverage."""
    },
    "Golduck": {
        "id": 55, "types": ["Water"],
        "profile": """Golduck is a strong Water type with good Special and Speed stats. 
        It uses Surf, Blizzard, and Psychic for excellent coverage. 
        Golduck is a versatile Special attacker suited for offensive players who want broad type coverage. 
        Very well-rounded Water type that handles many threats."""
    },
    "Mankey": {
        "id": 56, "types": ["Fighting"],
        "profile": """Mankey is a fast and aggressive Fighting type with high Attack. 
        It uses Karate Chop and Low Kick for Fighting damage early on. 
        Evolves into the powerful Primeape."""
    },
    "Primeape": {
        "id": 57, "types": ["Fighting"],
        "profile": """Primeape is a fast and powerful Fighting type with high Attack and Speed. 
        It uses High Jump Kick, Karate Chop, and Thrash for aggressive offense. 
        Primeape is a fast physical brawler for aggressive players who want a hard-hitting Fighting type. 
        Excellent against Normal, Ice, Rock, and Dark types."""
    },
    "Growlithe": {
        "id": 58, "types": ["Fire"],
        "profile": """Growlithe is a Fire type with access to Flamethrower and Agility for speed boosting. 
        It evolves into the powerful Arcanine and has decent early-game utility."""
    },
    "Arcanine": {
        "id": 59, "types": ["Fire"],
        "profile": """Arcanine is one of the strongest Fire types in Gen 1 with excellent Attack, Special, and Speed. 
        It uses Flamethrower, Fire Blast, and Extremespeed for powerful offense. 
        Arcanine is a fast and powerful Fire sweeper for aggressive offensive players who want a strong Fire type. 
        One of the best non-legendary Fire types in the game. Weak to Water, Ground, and Rock."""
    },
    "Poliwag": {
        "id": 60, "types": ["Water"],
        "profile": """Poliwag is a Water type that evolves through multiple forms. 
        It uses Water Gun and Hypnosis for early utility."""
    },
    "Poliwhirl": {
        "id": 61, "types": ["Water"],
        "profile": """Poliwhirl is a mid-stage Water type with Hypnosis and decent bulk. 
        It can use Amnesia and surf for offensive and support capabilities."""
    },
    "Poliwrath": {
        "id": 62, "types": ["Water", "Fighting"],
        "profile": """Poliwrath is a bulky Water Fighting type with good physical stats and access to Amnesia, Surf, and Submission. 
        It can set up Amnesia boosts and sweep with boosted Special attacks. 
        Poliwrath is a setup sweeper and physical tank for players who want a bulky dual-type powerhouse. 
        Excellent coverage against many types including Normal, Ice, Rock, Fire, and Ground."""
    },
    "Abra": {
        "id": 63, "types": ["Psychic"],
        "profile": """Abra is an extremely frail Psychic type that can only use Teleport. 
        It must be evolved quickly to be useful but has the potential to become the powerful Alakazam."""
    },
    "Kadabra": {
        "id": 64, "types": ["Psychic"],
        "profile": """Kadabra is a fast and powerful Psychic type with high Special and Speed. 
        It uses Psychic and Psybeam for strong Psychic damage and can Recover HP. 
        Kadabra is a fast glass cannon Special sweeper for offensive players who want raw Psychic power. 
        Extremely fragile but devastatingly fast and powerful."""
    },
    "Alakazam": {
        "id": 65, "types": ["Psychic"],
        "profile": """Alakazam is one of the best Pokémon in Gen 1 with the highest Speed and Special stats. 
        It uses Psychic, Recover, Thunder Wave, and Seismic Toss for a complete moveset. 
        Alakazam is an elite fast Special sweeper that can dominate entire teams. 
        Best for competitive players who want the strongest non-legendary Psychic type. 
        Fragile physically but nearly impossible to outspeed. Weak to Bug and Ghost."""
    },
    "Machop": {
        "id": 66, "types": ["Fighting"],
        "profile": """Machop is a strong Fighting type with high Attack. 
        It evolves into the powerful Machoke and Machamp."""
    },
    "Machoke": {
        "id": 67, "types": ["Fighting"],
        "profile": """Machoke is a powerful Fighting type with high Attack and good Defense. 
        It uses Submission and Karate Chop for Fighting damage and can tank physical hits well."""
    },
    "Machamp": {
        "id": 68, "types": ["Fighting"],
        "profile": """Machamp is a powerhouse physical Fighting type with the highest Attack among Fighting types in Gen 1. 
        It uses Submission, Body Slam, and Earthquake for devastating physical damage. 
        Machamp is a heavy-hitting physical brawler for players who want maximum physical power. 
        Excellent against Normal, Ice, and Rock types. Slow but incredibly strong."""
    },
    "Bellsprout": {
        "id": 69, "types": ["Grass", "Poison"],
        "profile": """Bellsprout is a Grass Poison type with high Attack and access to Sleep Powder and Razor Leaf. 
        It is surprisingly offensive for a Grass type and evolves into Weepinbell and Victreebel."""
    },
    "Weepinbell": {
        "id": 70, "types": ["Grass", "Poison"],
        "profile": """Weepinbell is a mid-stage Grass Poison attacker with decent Attack and access to Razor Leaf and Sleep Powder. 
        It has solid offensive capability for a mid-stage Pokémon."""
    },
    "Victreebel": {
        "id": 71, "types": ["Grass", "Poison"],
        "profile": """Victreebel is a fast and powerful Grass Poison type with high Attack and Special. 
        It uses Razor Leaf, Sleep Powder, and Wrap for aggressive offense and control. 
        Victreebel is an offensive Grass type sweeper for players who want a fast hard-hitting Grass attacker. 
        One of the better Grass types in Gen 1. Weak to Fire, Ice, Flying, and Psychic."""
    },
    "Tentacool": {
        "id": 72, "types": ["Water", "Poison"],
        "profile": """Tentacool is a Water Poison type with high Special Defense and access to Surf and Wrap. 
        It is a defensive Water type that can annoy opponents with wrap and poison."""
    },
    "Tentacruel": {
        "id": 73, "types": ["Water", "Poison"],
        "profile": """Tentacruel is a fast Water Poison type with excellent Special Defense and decent Speed. 
        It uses Surf, Blizzard, and Wrap for coverage. 
        Tentacruel is a fast defensive Water type for players who want bulk and speed combined. 
        Solid against many types and hard to take down due to high Special Defense."""
    },
    "Geodude": {
        "id": 74, "types": ["Rock", "Ground"],
        "profile": """Geodude is a Rock Ground type with very high Defense but low Special and Speed. 
        It evolves into Graveler and Golem and provides solid physical bulk."""
    },
    "Graveler": {
        "id": 75, "types": ["Rock", "Ground"],
        "profile": """Graveler is a mid-stage Rock Ground type with high Defense and access to Earthquake and Rock Slide. 
        It is a bulky physical wall that can take physical hits well."""
    },
    "Golem": {
        "id": 76, "types": ["Rock", "Ground"],
        "profile": """Golem is a physically dominant Rock Ground type with very high Defense and Attack. 
        It uses Earthquake and Rock Slide for powerful STAB attacks. 
        Golem is a tank and physical sweeper for players who want maximum physical bulk and power. 
        Weak to Water, Grass, Ice, and Fighting but resists many physical attacks. 
        4x weakness to Water is a major drawback."""
    },
    "Ponyta": {
        "id": 77, "types": ["Fire"],
        "profile": """Ponyta is a fast Fire type that evolves into Rapidash. 
        It uses Flamethrower and Agility for speed boosting and Fire damage."""
    },
    "Rapidash": {
        "id": 78, "types": ["Fire"],
        "profile": """Rapidash is a fast and elegant Fire type with high Speed and decent Attack. 
        It uses Flamethrower and Fire Blast for strong Fire damage and Agility for even more speed. 
        Rapidash is a speedy Fire attacker for aggressive players who want a stylish fast Fire type. 
        Weak to Water, Ground, and Rock."""
    },
    "Slowpoke": {
        "id": 79, "types": ["Water", "Psychic"],
        "profile": """Slowpoke is an extremely slow but very bulky Water Psychic type. 
        It has high HP and Special and uses Surf, Psychic, and Amnesia. 
        Slowpoke can become a powerful setup sweeper after Amnesia boosts despite its terrible Speed. 
        For defensive players who don't mind going last but want incredible bulk and power."""
    },
    "Slowbro": {
        "id": 80, "types": ["Water", "Psychic"],
        "profile": """Slowbro is one of the bulkiest Pokémon in Gen 1 with excellent Defense and Special. 
        It uses Surf, Psychic, Amnesia, and Recover for an incredibly powerful and durable set. 
        Slowbro is an Amnesia sweeper and defensive wall for players who want a nearly unkillable setup sweeper. 
        One of the strongest Pokémon in Gen 1 competitively. Slow but incredibly powerful."""
    },
    "Magnemite": {
        "id": 81, "types": ["Electric"],
        "profile": """Magnemite is an Electric type with decent Special stats. 
        It uses Thunderbolt and Thunder Wave for Electric offense and paralysis support. 
        Evolves into the stronger Magneton."""
    },
    "Magneton": {
        "id": 82, "types": ["Electric"],
        "profile": """Magneton is a strong Electric type with high Special and access to Thunderbolt, Thunder Wave, and Screech. 
        It is a solid Special Electric attacker with paralysis utility. 
        Magneton suits offensive players who want a reliable Electric attacker. 
        Ground types are immune to its Electric moves."""
    },
    "Farfetchd": {
        "id": 83, "types": ["Normal", "Flying"],
        "profile": """Farfetch'd is a Normal Flying type with the highest critical hit ratio due to its leek item in later gens. 
        In Gen 1 it has decent Attack but is generally outclassed by other Flying types. 
        A novelty pick for players who enjoy unique and rare Pokémon."""
    },
    "Doduo": {
        "id": 84, "types": ["Normal", "Flying"],
        "profile": """Doduo is a fast Normal Flying type with high Attack and access to Drill Peck. 
        It evolves into Dodrio and can serve as a fast physical attacker."""
    },
    "Dodrio": {
        "id": 85, "types": ["Normal", "Flying"],
        "profile": """Dodrio is a fast and powerful Normal Flying type with high Attack and Speed. 
        It uses Drill Peck and Tri Attack for strong damage. 
        Dodrio is a fast physical sweeper for aggressive players who want speed and power. 
        Excellent against Bug, Grass, and Fighting. Weak to Electric, Ice, and Rock."""
    },
    "Seel": {
        "id": 86, "types": ["Water"],
        "profile": """Seel is a Water type that evolves into Dewgong. 
        It has decent bulk and uses Ice Beam for Ice coverage alongside Water moves."""
    },
    "Dewgong": {
        "id": 87, "types": ["Water", "Ice"],
        "profile": """Dewgong is a bulky Water Ice type with access to Surf, Blizzard, Ice Beam, and Rest. 
        It is a durable tank that can stall with Rest and deal consistent Ice and Water damage. 
        Dewgong is a defensive staller for players who want a resilient Ice Water wall. 
        Resists Ice and Water but weak to Electric, Grass, Rock, and Fighting."""
    },
    "Grimer": {
        "id": 88, "types": ["Poison"],
        "profile": """Grimer is a Poison type with decent HP and access to Minimize and Sludge. 
        It can be annoying with evasion stalling. Evolves into Muk."""
    },
    "Muk": {
        "id": 89, "types": ["Poison"],
        "profile": """Muk is a bulky Poison type with high HP and decent Attack. 
        It uses Sludge, Minimize, and Fire Blast for coverage. 
        Muk is a defensive Poison type for players who want a high HP tank with status utility. 
        Limited by its low Speed and poor defensive typing."""
    },
    "Shellder": {
        "id": 90, "types": ["Water"],
        "profile": """Shellder is a fast Water type that evolves into Cloyster. 
        It has high Defense and uses Surf and Blizzard for coverage."""
    },
    "Cloyster": {
        "id": 91, "types": ["Water", "Ice"],
        "profile": """Cloyster has the highest Defense stat in Gen 1 making it nearly impervious to physical attacks. 
        It uses Surf, Blizzard, and Spikes for incredible defensive and offensive utility. 
        Cloyster is the ultimate physical wall for defensive players who want maximum Defense. 
        Weak to Electric, Grass, Rock, and Fighting on the special side."""
    },
    "Gastly": {
        "id": 92, "types": ["Ghost", "Poison"],
        "profile": """Gastly is a Ghost Poison type with very high Special but extremely low bulk. 
        It uses Hypnosis, Lick, and Night Shade for disruption. 
        In Gen 1 Ghost moves don't affect Psychic types but Gastly can use Psychic itself. 
        Evolves into the powerful Haunter and Gengar."""
    },
    "Haunter": {
        "id": 93, "types": ["Ghost", "Poison"],
        "profile": """Haunter is a fast Ghost Poison type with high Special and access to Hypnosis, Psychic, and Thunderbolt. 
        It can put opponents to sleep and then attack freely. 
        Haunter is a fast sleep-inducing Special attacker for disruptive players who enjoy ghost type strategies."""
    },
    "Gengar": {
        "id": 94, "types": ["Ghost", "Poison"],
        "profile": """Gengar is one of the best Pokémon in Gen 1 with very high Special and Speed. 
        It uses Hypnosis, Thunderbolt, Ice Punch, and Psychic for devastating coverage. 
        Gengar is an elite Special sweeper and sleep inducer for competitive players who want the strongest Ghost type. 
        Extremely fast and powerful. Only weak to Ground and Psychic. 
        Normal and Fighting moves cannot touch it at all."""
    },
    "Onix": {
        "id": 95, "types": ["Rock", "Ground"],
        "profile": """Onix has the highest Defense in Gen 1 but terrible Special and Attack stats. 
        It is a niche defensive pick that struggles to deal meaningful damage. 
        Only really useful for its extreme physical bulk."""
    },
    "Drowzee": {
        "id": 96, "types": ["Psychic"],
        "profile": """Drowzee is a Psychic type with decent Special and access to Hypnosis and Psychic. 
        It can put opponents to sleep and deal Psychic damage. Evolves into Hypno."""
    },
    "Hypno": {
        "id": 97, "types": ["Psychic"],
        "profile": """Hypno is a bulky Psychic type with solid Special and HP and access to Hypnosis, Psychic, and Fire Punch. 
        It is a defensive Psychic type that combines sleep utility with solid bulk. 
        Hypno suits defensive players who want a tanky Psychic type with disruption options. 
        Slower than Alakazam but more durable."""
    },
    "Krabby": {
        "id": 98, "types": ["Water"],
        "profile": """Krabby is a Water type with the highest Attack in Gen 1 among non-legendary Pokémon at base. 
        It uses Crabhammer for devastating physical Water damage. Evolves into Kingler."""
    },
    "Kingler": {
        "id": 99, "types": ["Water"],
        "profile": """Kingler has one of the highest Attack stats in Gen 1 and uses Crabhammer for massive physical Water damage. 
        It is a hard-hitting physical Water attacker for players who want maximum physical power in a Water type. 
        Very slow and frail specially but hits incredibly hard physically."""
    },
    "Voltorb": {
        "id": 100, "types": ["Electric"],
        "profile": """Voltorb is an extremely fast Electric type that specializes in Explosion for massive damage. 
        It uses Thunderbolt and Explosion as its primary moves. Evolves into Electrode. 
        A fast disruptive pick for players who want explosive utility."""
    },
    "Electrode": {
        "id": 101, "types": ["Electric"],
        "profile": """Electrode is the fastest Pokémon in Gen 1 with blinding Speed. 
        It uses Thunderbolt, Thunder Wave, and Explosion for fast offense and disruption. 
        Electrode is the fastest attacker in Gen 1 for players who need maximum Speed. 
        Using Explosion allows it to sacrifice itself for massive damage. 
        Ground types are immune to its Electric moves."""
    },
    "Exeggcute": {
        "id": 102, "types": ["Grass", "Psychic"],
        "profile": """Exeggcute is a Grass Psychic type with access to Sleep Powder and Hypnosis. 
        It evolves into the powerful Exeggutor and provides sleep utility."""
    },
    "Exeggutor": {
        "id": 103, "types": ["Grass", "Psychic"],
        "profile": """Exeggutor is a powerhouse Grass Psychic type with extremely high Special stats. 
        It uses Psychic, Sleep Powder, Egg Bomb, and Blizzard for exceptional coverage. 
        Exeggutor is one of the strongest Special attackers in Gen 1. 
        Best for offensive players who want a devastatingly powerful Grass Psychic powerhouse. 
        Weak to Bug, Fire, Ice, Flying, Poison, and Ghost but hits incredibly hard."""
    },
    "Cubone": {
        "id": 104, "types": ["Ground"],
        "profile": """Cubone is a Ground type with decent Defense and access to Bonemerang and Earthquake. 
        It uses the Thick Club item in later gens for massive Attack but in Gen 1 is a moderate Ground attacker."""
    },
    "Marowak": {
        "id": 105, "types": ["Ground"],
        "profile": """Marowak is a Ground type with solid Defense and decent Attack. 
        It uses Earthquake and Bonemerang for Ground damage. 
        Marowak is a physical Ground attacker with decent bulk for players who want a reliable Ground type. 
        Slower than Dugtrio but more durable."""
    },
    "Hitmonlee": {
        "id": 106, "types": ["Fighting"],
        "profile": """Hitmonlee is a powerful Fighting type with the highest Attack among Fighting types in Gen 1. 
        It uses High Jump Kick and Jump Kick for devastating Fighting damage. 
        Hitmonlee is a glass cannon Fighting sweeper for aggressive players who want maximum Fighting damage. 
        Very fast for a Fighting type. Weak to Flying and Psychic."""
    },
    "Hitmonchan": {
        "id": 107, "types": ["Fighting"],
        "profile": """Hitmonchan is a Fighting type with excellent elemental punch coverage including Ice Punch, Fire Punch, and Thunderpunch. 
        It has good Special Defense and decent Attack. 
        Hitmonchan is a versatile Fighting type for players who want elemental coverage alongside Fighting moves. 
        More well-rounded than Hitmonlee but slightly less raw power."""
    },
    "Lickitung": {
        "id": 108, "types": ["Normal"],
        "profile": """Lickitung is a bulky Normal type with high HP and access to Amnesia, Blizzard, and Thunderbolt. 
        It can set up Amnesia and sweep with its Special moves. 
        A niche setup sweeper for players who want an unexpected bulky Normal threat."""
    },
    "Koffing": {
        "id": 109, "types": ["Poison"],
        "profile": """Koffing is a Poison type with very high Defense and access to Sludge and Explosion. 
        It can take physical hits well and explode for massive damage. Evolves into Weezing."""
    },
    "Weezing": {
        "id": 110, "types": ["Poison"],
        "profile": """Weezing is a Poison type with very high Defense and access to Sludge, Explosion, and Fire Blast. 
        It is a physically bulky Poison type that can explode for massive damage. 
        Weezing is a defensive Poison type and Explosion user for players who want a tanky disruptor. 
        Excellent physical wall but weak to Psychic and Ground."""
    },
    "Rhyhorn": {
        "id": 111, "types": ["Ground", "Rock"],
        "profile": """Rhyhorn is a Ground Rock type with high HP and Attack but terrible Speed and Special. 
        It uses Earthquake and Rock Slide for physical damage. Evolves into Rhydon."""
    },
    "Rhydon": {
        "id": 112, "types": ["Ground", "Rock"],
        "profile": """Rhydon is a massive physical powerhouse with one of the highest Attack stats in Gen 1. 
        It uses Earthquake, Rock Slide, and Strength for devastating physical damage. 
        Rhydon is the ultimate physical tank and sweeper for players who want raw physical dominance. 
        4x weakness to Water and Grass is a critical flaw but it hits harder than almost anything else."""
    },
    "Chansey": {
        "id": 113, "types": ["Normal"],
        "profile": """Chansey has the highest HP stat in Gen 1 and excellent Special Defense. 
        It uses Soft-Boiled for reliable recovery, Seismic Toss for consistent damage, and Thunder Wave for paralysis. 
        Chansey is the ultimate defensive wall and support Pokémon for defensive players who want an unkillable healer. 
        Nearly impossible to knock out due to massive HP. Weak only to Fighting."""
    },
    "Tangela": {
        "id": 114, "types": ["Grass"],
        "profile": """Tangela is a Grass type with very high Defense and access to Sleep Powder and Mega Drain. 
        It is a physically defensive Grass type that can tank physical hits surprisingly well. 
        Tangela suits defensive players who want a physically bulky Grass type."""
    },
    "Kangaskhan": {
        "id": 115, "types": ["Normal"],
        "profile": """Kangaskhan is a bulky Normal type with high HP and decent Attack. 
        It uses Body Slam, Earthquake, and Blizzard for broad coverage. 
        Kangaskhan is a well-rounded physical attacker and tank for balanced players who want versatility. 
        Solid across the board with no glaring weaknesses."""
    },
    "Horsea": {
        "id": 116, "types": ["Water"],
        "profile": """Horsea is a fast Water type with high Special and access to Surf and Agility. 
        It can boost speed with Agility and attack with Surf. Evolves into Seadra."""
    },
    "Seadra": {
        "id": 117, "types": ["Water"],
        "profile": """Seadra is a fast Water type with good Special and Speed. 
        It uses Surf, Blizzard, and Agility for fast Special offense. 
        Seadra is a fast Special Water attacker for offensive players who want speed and Special power."""
    },
    "Goldeen": {
        "id": 118, "types": ["Water"],
        "profile": """Goldeen is a Water type with decent Attack and access to Horn Attack and Surf. 
        It is mostly used as an HM slave but evolves into Seaking."""
    },
    "Seaking": {
        "id": 119, "types": ["Water"],
        "profile": """Seaking is a Water type with decent Attack and Special and access to Surf and Blizzard. 
        It is a moderate Water attacker that is generally outclassed by stronger Water types."""
    },
    "Staryu": {
        "id": 120, "types": ["Water"],
        "profile": """Staryu is a fast Water type with good Special and Speed and access to Recover for reliable healing. 
        It uses Surf, Thunderbolt, Ice Beam, and Recover for excellent coverage and longevity. 
        Staryu evolves into Starmie which is one of the best Pokémon in Gen 1."""
    },
    "Starmie": {
        "id": 121, "types": ["Water", "Psychic"],
        "profile": """Starmie is one of the best Pokémon in Gen 1 with excellent Speed, Special, and move coverage. 
        It uses Surf, Thunderbolt, Ice Beam, and Recover for complete type coverage and longevity. 
        Starmie is an elite all-rounder for competitive players who want the perfect Water Psychic sweeper. 
        Covers nearly every type and can recover HP reliably. One of the most used Pokémon competitively."""
    },
    "Mr. Mime": {
        "id": 122, "types": ["Psychic"],
        "profile": """Mr. Mime is a Psychic type with high Special and access to Psychic, Thunderbolt, and Barrier. 
        It is a fragile but powerful Special attacker. 
        Mr. Mime suits offensive players who want a strong Psychic type with good coverage but don't need bulk."""
    },
    "Scyther": {
        "id": 123, "types": ["Bug", "Flying"],
        "profile": """Scyther is a fast and hard-hitting Bug Flying type with high Attack and Speed. 
        It uses Slash with a high critical hit ratio and Wing Attack for Flying coverage. 
        Scyther is a fast physical sweeper for aggressive players who want a speedy physical Bug type. 
        One of the best physical attackers in Gen 1. Weak to Rock, Fire, and Electric."""
    },
    "Jynx": {
        "id": 124, "types": ["Ice", "Psychic"],
        "profile": """Jynx is a fast Ice Psychic type with high Special and access to Blizzard, Psychic, and Lovely Kiss for sleep. 
        It is a fast sleep-inducing Special sweeper for offensive players who want sleep and Ice Psychic coverage. 
        Excellent offensive typing and movepool. Fragile but fast."""
    },
    "Electabuzz": {
        "id": 125, "types": ["Electric"],
        "profile": """Electabuzz is a fast Electric type with high Speed and Special. 
        It uses Thunderbolt, Thunder Wave, and Ice Punch for excellent coverage. 
        Electabuzz is a fast Special Electric attacker for offensive players who want reliable Electric power. 
        One of the better Electric types in Gen 1. Ground types are immune to its Electric moves."""
    },
    "Magmar": {
        "id": 126, "types": ["Fire"],
        "profile": """Magmar is a fast Fire type with high Speed and Special. 
        It uses Flamethrower, Fire Blast, and Ice Punch for coverage. 
        Magmar is a fast Special Fire attacker for offensive players who want a strong Fire type with speed. 
        Similar to Electabuzz but for Fire. Weak to Water, Ground, and Rock."""
    },
    "Pinsir": {
        "id": 127, "types": ["Bug"],
        "profile": """Pinsir is a powerful Bug type with the highest Attack among Bug types in Gen 1. 
        It uses Slash, Seismic Toss, and Submission for physical coverage. 
        Pinsir is a hard-hitting physical Bug type for aggressive players who want a strong physical attacker. 
        Despite being Bug type, Pinsir is very threatening physically."""
    },
    "Tauros": {
        "id": 128, "types": ["Normal"],
        "profile": """Tauros is arguably the best Pokémon in Gen 1 competitively with high Attack, Speed, and excellent bulk. 
        It uses Body Slam, Hyper Beam, Earthquake, and Blizzard for devastating coverage. 
        Tauros is the premier physical sweeper in Gen 1 and the top competitive pick. 
        Best for competitive players who want the strongest physical attacker available. 
        Virtually no weaknesses as a Normal type."""
    },
    "Magikarp": {
        "id": 129, "types": ["Water"],
        "profile": """Magikarp is completely useless in battle and can only use Splash. 
        However it evolves into the legendary Gyarados. 
        Worthless in battle but with great evolutionary potential."""
    },
    "Gyarados": {
        "id": 130, "types": ["Water", "Flying"],
        "profile": """Gyarados is a fearsome Water Flying type with the highest Attack in Gen 1. 
        It uses Surf, Blizzard, Thunderbolt, and Body Slam for incredible coverage. 
        Gyarados is a legendary physical and special sweeper for offensive players who want maximum power. 
        One of the most threatening Pokémon in Gen 1. 4x weakness to Electric is a critical flaw."""
    },
    "Lapras": {
        "id": 131, "types": ["Water", "Ice"],
        "profile": """Lapras is a massive bulky Water Ice type with the highest HP of any non-legendary in Gen 1. 
        It uses Surf, Blizzard, Thunderbolt, and Ice Beam for excellent coverage. 
        Lapras is a defensive juggernaut for players who want a tanky powerhouse with broad coverage. 
        Excellent bulk and coverage make it one of the best Pokémon in Gen 1. 
        Weak to Electric, Grass, Rock, and Fighting but incredibly hard to kill."""
    },
    "Ditto": {
        "id": 132, "types": ["Normal"],
        "profile": """Ditto can transform into any Pokémon and copy its stats and moves. 
        It is a wild card utility Pokémon that can mirror any threat. 
        Ditto is a unique choice for creative players who want to copy the opponent's strongest Pokémon. 
        Unpredictable and fun but inconsistent in competitive scenarios."""
    },
    "Eevee": {
        "id": 133, "types": ["Normal"],
        "profile": """Eevee is a Normal type that can evolve into multiple different typed Pokémon. 
        It has decent stats and can use a variety of moves. 
        Best evolved into Vaporeon, Jolteon, or Flareon depending on team needs."""
    },
    "Vaporeon": {
        "id": 134, "types": ["Water"],
        "profile": """Vaporeon is a bulky Water type with the highest HP among Eevee evolutions and excellent Special. 
        It uses Surf, Blizzard, and Acid Armor for incredible bulk and offense. 
        Vaporeon is a bulky Special Water attacker for defensive players who want a tanky Water type powerhouse. 
        One of the best Water types in Gen 1 alongside Starmie and Lapras."""
    },
    "Jolteon": {
        "id": 135, "types": ["Electric"],
        "profile": """Jolteon is the fastest Electric type in Gen 1 with incredible Speed and high Special. 
        It uses Thunderbolt, Thunder Wave, and Pin Missile for fast Electric offense. 
        Jolteon is the premier Electric type sweeper for offensive players who need maximum Speed. 
        Nearly impossible to outspeed. Ground types are immune to its moves."""
    },
    "Flareon": {
        "id": 136, "types": ["Fire"],
        "profile": """Flareon is a Fire type with high Attack and decent Special. 
        It uses Flamethrower and Fire Blast for Fire damage. 
        Generally outclassed by Arcanine and Charizard but a solid Fire type option."""
    },
    "Porygon": {
        "id": 137, "types": ["Normal"],
        "profile": """Porygon is a Normal type with decent Special and access to Thunderbolt, Ice Beam, and Agility. 
        It can boost Speed with Agility and attack with diverse coverage. 
        Porygon is an unconventional Special attacker for players who want a unique Normal type with broad coverage."""
    },
    "Omanyte": {
        "id": 138, "types": ["Rock", "Water"],
        "profile": """Omanyte is a Rock Water type fossil Pokémon with high Defense and Special. 
        It uses Surf, Ice Beam, and Spike Cannon for coverage. Evolves into Omastar."""
    },
    "Omastar": {
        "id": 139, "types": ["Rock", "Water"],
        "profile": """Omastar is a powerful Rock Water type with very high Special and decent Defense. 
        It uses Surf, Blizzard, and Ice Beam for excellent coverage. 
        Omastar is a strong Special attacker for offensive players who want a hard-hitting fossil Pokémon. 
        One of the better defensive and offensive Water types in Gen 1."""
    },
    "Kabuto": {
        "id": 140, "types": ["Rock", "Water"],
        "profile": """Kabuto is a Rock Water type fossil with high Attack and decent Speed. 
        It uses Slash and Surf for physical and special coverage. Evolves into Kabutops."""
    },
    "Kabutops": {
        "id": 141, "types": ["Rock", "Water"],
        "profile": """Kabutops is a fast and powerful Rock Water type with high Attack and Speed. 
        It uses Slash, Surf, and Swords Dance for devastating physical offense. 
        Kabutops is a fast physical sweeper for aggressive players who want a strong physical Water Rock attacker. 
        One of the better physical sweepers in Gen 1."""
    },
    "Aerodactyl": {
        "id": 142, "types": ["Rock", "Flying"],
        "profile": """Aerodactyl is the fastest non-legendary Pokémon in Gen 1 with incredible Speed and decent Attack. 
        It uses Rock Slide, Hyper Beam, and Sky Attack for fast offense. 
        Aerodactyl is a lightning-fast physical sweeper for aggressive players who want maximum Speed. 
        Only Electrode is faster. Weak to Water, Rock, Electric, and Ice."""
    },
    "Snorlax": {
        "id": 143, "types": ["Normal"],
        "profile": """Snorlax is arguably the best Pokémon in Gen 1 along with Tauros with massive HP and excellent Special. 
        It uses Body Slam, Earthquake, Blizzard, and Rest for complete coverage and recovery. 
        Snorlax is a legendary tank and sweeper for players who want the ultimate bulky powerhouse. 
        Nearly unkillable with Rest and hits incredibly hard. One of the top competitive picks in Gen 1."""
    },
    "Articuno": {
        "id": 144, "types": ["Ice", "Flying"],
        "profile": """Articuno is a legendary Ice Flying type with high Special and decent bulk. 
        It uses Blizzard, Ice Beam, and Agility for fast Ice offense. 
        Articuno is a legendary Ice sweeper for players who want a powerful and fast Ice type. 
        Excellent against Dragon, Flying, Grass, and Ground but weak to Rock, Fire, and Electric."""
    },
    "Zapdos": {
        "id": 145, "types": ["Electric", "Flying"],
        "profile": """Zapdos is one of the best Pokémon in Gen 1 and the strongest legendary Electric type. 
        It has high Special and Speed and uses Thunderbolt, Drill Peck, and Thunder Wave. 
        Zapdos is a legendary Electric sweeper and disruptor for competitive players who want the best Electric type. 
        Only weak to Ice and Rock. Ground immunity makes it unique among Electric types."""
    },
    "Moltres": {
        "id": 146, "types": ["Fire", "Flying"],
        "profile": """Moltres is a legendary Fire Flying type with high Special and decent Speed. 
        It uses Fire Blast, Flamethrower, and Agility for powerful Fire offense. 
        Moltres is a legendary Fire sweeper for players who want a powerful and fast Fire attacker. 
        Excellent offensive power but the Rock weakness is severe."""
    },
    "Dratini": {
        "id": 147, "types": ["Dragon"],
        "profile": """Dratini is a Dragon type that evolves through Dragonair into the legendary Dragonite. 
        It has decent stats and learns Wrap, Slam, and eventually powerful moves. 
        Mostly used as an evolution stepping stone to Dragonite."""
    },
    "Dragonair": {
        "id": 148, "types": ["Dragon"],
        "profile": """Dragonair is a Dragon type with decent stats and access to Slam, Agility, and Thunder Wave. 
        It is a graceful Pokémon that serves as the penultimate form before Dragonite."""
    },
    "Dragonite": {
        "id": 149, "types": ["Dragon", "Flying"],
        "profile": """Dragonite is one of the most powerful Pokémon in Gen 1 with incredible stats across the board. 
        It uses Agility, Wrap, Thunder, Blizzard, and Fire Blast for legendary coverage. 
        Dragonite is a legendary sweeper and powerhouse for players who want the most powerful Pokémon available. 
        One of the highest stat totals in Gen 1. Weak to Ice and Rock but can cover nearly everything else."""
    },
    "Mewtwo": {
        "id": 150, "types": ["Psychic"],
        "profile": """Mewtwo is the most powerful Pokémon in Gen 1 with the highest stats of any Pokémon. 
        It uses Psychic, Amnesia, Recover, and Blizzard for essentially unstoppable offense. 
        Mewtwo is a godlike Psychic sweeper that dominates everything. 
        Banned in most competitive formats due to being impossibly overpowered. 
        For players who want absolute maximum power with no restrictions."""
    },
    "Mew": {
        "id": 151, "types": ["Psychic"],
        "profile": """Mew is a mythical Psychic type that can learn every TM and HM move in Gen 1. 
        It has perfect balanced stats and can fulfill any role on a team. 
        Mew is the ultimate versatile wildcard for players who want a Pokémon that can do anything. 
        Rare and mythical with endless customization potential."""
    }
}
