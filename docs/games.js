/* Retro Gut Check — game data
 *
 * 25 games per system, drawn from the consensus of published "best of" lists
 * (Nintendo Life, GamesRadar, IGN, Game Informer). Source rankings are
 * deliberately NOT stored here — membership is all we borrowed. Nothing in the
 * app should ever tell you how somebody else ordered these.
 *
 * Fields: t = title, g = genre bucket (used for grouping), s = specific
 * descriptor shown on the card, y = year, w = Wikipedia article title.
 */

const SYSTEMS = [
  { id: 'gb',   name: 'Game Boy',          short: 'GB',  years: '1989–1998' },
  { id: 'gbc',  name: 'Game Boy Color',    short: 'GBC', years: '1998–2001' },
  { id: 'gba',  name: 'Game Boy Advance',  short: 'GBA', years: '2001–2007' },
  { id: 'nes',  name: 'NES',               short: 'NES', years: '1985–1994' },
  { id: 'snes', name: 'Super Nintendo',    short: 'SNES', years: '1991–1997' },
  { id: 'gen',  name: 'Sega Genesis',      short: 'GEN', years: '1989–1997' }
];

/* Genre display order. Games sort alphabetically inside each bucket. */
const GENRES = [
  'Platformer',
  'Action-Adventure',
  'RPG',
  'Strategy',
  'Shooter',
  "Beat 'em Up",
  'Fighting',
  'Racing',
  'Puzzle',
  'Sports',
  'Other'
];

const GAMES = {
  gb: [
    { t: 'Tetris', g: 'Puzzle', s: 'Falling-block', y: 1989, w: 'Tetris (Game Boy video game)' },
    { t: "The Legend of Zelda: Link's Awakening", g: 'Action-Adventure', s: 'Top-down adventure', y: 1993, w: "The Legend of Zelda: Link's Awakening" },
    { t: 'Pokémon Red and Blue', g: 'RPG', s: 'Monster-collecting RPG', y: 1996, w: 'Pokémon Red, Blue, and Yellow' },
    { t: 'Super Mario Land 2: 6 Golden Coins', g: 'Platformer', s: '2D platformer', y: 1992, w: 'Super Mario Land 2: 6 Golden Coins' },
    { t: 'Metroid II: Return of Samus', g: 'Action-Adventure', s: 'Metroidvania', y: 1991, w: 'Metroid II: Return of Samus' },
    { t: 'Wario Land: Super Mario Land 3', g: 'Platformer', s: '2D platformer', y: 1994, w: 'Wario Land: Super Mario Land 3' },
    { t: "Kirby's Dream Land 2", g: 'Platformer', s: '2D platformer', y: 1995, w: "Kirby's Dream Land 2" },
    { t: 'Donkey Kong', g: 'Platformer', s: 'Puzzle-platformer', y: 1994, w: 'Donkey Kong (1994 video game)' },
    { t: 'Super Mario Land', g: 'Platformer', s: '2D platformer', y: 1989, w: 'Super Mario Land' },
    { t: "Kirby's Dream Land", g: 'Platformer', s: '2D platformer', y: 1992, w: "Kirby's Dream Land" },
    { t: 'Mega Man V', g: 'Platformer', s: 'Action-platformer', y: 1994, w: 'Mega Man V (Game Boy)' },
    { t: "Castlevania II: Belmont's Revenge", g: 'Platformer', s: 'Action-platformer', y: 1991, w: "Castlevania II: Belmont's Revenge" },
    { t: "Gargoyle's Quest", g: 'Action-Adventure', s: 'Action-RPG hybrid', y: 1990, w: "Gargoyle's Quest" },
    { t: 'Kid Icarus: Of Myths and Monsters', g: 'Platformer', s: 'Action-platformer', y: 1991, w: 'Kid Icarus: Of Myths and Monsters' },
    { t: 'Final Fantasy Adventure', g: 'RPG', s: 'Action RPG', y: 1991, w: 'Final Fantasy Adventure' },
    { t: 'The Final Fantasy Legend', g: 'RPG', s: 'Turn-based RPG', y: 1989, w: 'The Final Fantasy Legend' },
    { t: 'Wario Land II', g: 'Platformer', s: '2D platformer', y: 1998, w: 'Wario Land II' },
    { t: 'Tetris Attack', g: 'Puzzle', s: 'Match-three', y: 1996, w: 'Tetris Attack' },
    { t: 'Mole Mania', g: 'Puzzle', s: 'Action-puzzle', y: 1996, w: 'Mole Mania' },
    { t: 'Dr. Mario', g: 'Puzzle', s: 'Falling-block', y: 1990, w: 'Dr. Mario' },
    { t: "Mario's Picross", g: 'Puzzle', s: 'Nonogram', y: 1995, w: "Mario's Picross" },
    { t: 'Balloon Kid', g: 'Platformer', s: '2D platformer', y: 1990, w: 'Balloon Kid' },
    { t: 'Trip World', g: 'Platformer', s: '2D platformer', y: 1992, w: 'Trip World' },
    { t: 'Operation C', g: 'Shooter', s: 'Run-and-gun', y: 1991, w: 'Operation C' },
    { t: 'Harvest Moon GB', g: 'Other', s: 'Farming sim', y: 1997, w: 'Harvest Moon GB' }
  ],

  gbc: [
    { t: 'The Legend of Zelda: Oracle of Seasons', g: 'Action-Adventure', s: 'Top-down adventure', y: 2001, w: 'Oracle of Seasons and Oracle of Ages' },
    { t: 'The Legend of Zelda: Oracle of Ages', g: 'Action-Adventure', s: 'Top-down adventure', y: 2001, w: 'Oracle of Seasons and Oracle of Ages' },
    { t: 'Pokémon Gold and Silver', g: 'RPG', s: 'Monster-collecting RPG', y: 1999, w: 'Pokémon Gold and Silver' },
    { t: 'Pokémon Crystal', g: 'RPG', s: 'Monster-collecting RPG', y: 2000, w: 'Pokémon Crystal' },
    { t: 'Metal Gear: Ghost Babel', g: 'Other', s: 'Stealth action', y: 2000, w: 'Metal Gear: Ghost Babel' },
    { t: 'Dragon Warrior III', g: 'RPG', s: 'Turn-based RPG', y: 2001, w: 'Dragon Quest III' },
    { t: 'Super Mario Bros. Deluxe', g: 'Platformer', s: '2D platformer', y: 1999, w: 'Super Mario Bros. Deluxe' },
    { t: 'Wario Land 3', g: 'Platformer', s: '2D platformer', y: 2000, w: 'Wario Land 3' },
    { t: 'Shantae', g: 'Platformer', s: 'Action-platformer', y: 2002, w: 'Shantae (video game)' },
    { t: 'Pokémon Trading Card Game', g: 'Other', s: 'Card battler', y: 1998, w: 'Pokémon Trading Card Game (video game)' },
    { t: 'Survival Kids', g: 'Other', s: 'Survival adventure', y: 1999, w: 'Survival Kids' },
    { t: 'Dragon Warrior Monsters', g: 'RPG', s: 'Monster-collecting RPG', y: 1998, w: 'Dragon Quest Monsters' },
    { t: 'Donkey Kong Country', g: 'Platformer', s: '2D platformer', y: 2000, w: 'Donkey Kong Country' },
    { t: 'Tetris DX', g: 'Puzzle', s: 'Falling-block', y: 1998, w: 'Tetris DX' },
    { t: 'Bionic Commando: Elite Forces', g: 'Platformer', s: 'Action-platformer', y: 2000, w: 'Bionic Commando: Elite Forces' },
    { t: 'Resident Evil Gaiden', g: 'Other', s: 'Survival horror', y: 2001, w: 'Resident Evil Gaiden' },
    { t: 'Mario Golf', g: 'Sports', s: 'Golf RPG', y: 1999, w: 'Mario Golf (video game)' },
    { t: 'Mario Tennis', g: 'Sports', s: 'Tennis RPG', y: 2000, w: 'Mario Tennis' },
    { t: "Conker's Pocket Tales", g: 'Action-Adventure', s: 'Top-down adventure', y: 1999, w: "Conker's Pocket Tales" },
    { t: "The Legend of Zelda: Link's Awakening DX", g: 'Action-Adventure', s: 'Top-down adventure', y: 1998, w: "The Legend of Zelda: Link's Awakening" },
    { t: 'Warlocked', g: 'Strategy', s: 'Real-time strategy', y: 2000, w: 'Warlocked' },
    { t: 'Toki Tori', g: 'Puzzle', s: 'Puzzle-platformer', y: 2001, w: 'Toki Tori' },
    { t: 'R-Type DX', g: 'Shooter', s: 'Side-scrolling shmup', y: 1998, w: 'R-Type DX' },
    { t: 'Grand Theft Auto', g: 'Action-Adventure', s: 'Open-world action', y: 1999, w: 'Grand Theft Auto (video game)' },
    { t: 'Lufia: The Legend Returns', g: 'RPG', s: 'Turn-based RPG', y: 2001, w: 'Lufia: The Legend Returns' }
  ],

  gba: [
    { t: 'The Legend of Zelda: The Minish Cap', g: 'Action-Adventure', s: 'Top-down adventure', y: 2004, w: 'The Legend of Zelda: The Minish Cap' },
    { t: 'Metroid Fusion', g: 'Action-Adventure', s: 'Metroidvania', y: 2002, w: 'Metroid Fusion' },
    { t: 'Metroid: Zero Mission', g: 'Action-Adventure', s: 'Metroidvania', y: 2004, w: 'Metroid: Zero Mission' },
    { t: 'Castlevania: Aria of Sorrow', g: 'Action-Adventure', s: 'Metroidvania', y: 2003, w: 'Castlevania: Aria of Sorrow' },
    { t: 'Advance Wars', g: 'Strategy', s: 'Turn-based tactics', y: 2001, w: 'Advance Wars' },
    { t: 'Advance Wars 2: Black Hole Rising', g: 'Strategy', s: 'Turn-based tactics', y: 2003, w: 'Advance Wars 2: Black Hole Rising' },
    { t: 'Fire Emblem', g: 'Strategy', s: 'Tactical RPG', y: 2003, w: 'Fire Emblem: The Blazing Blade' },
    { t: 'Golden Sun', g: 'RPG', s: 'Turn-based RPG', y: 2001, w: 'Golden Sun' },
    { t: 'Mario & Luigi: Superstar Saga', g: 'RPG', s: 'Action RPG', y: 2003, w: 'Mario & Luigi: Superstar Saga' },
    { t: 'Pokémon FireRed and LeafGreen', g: 'RPG', s: 'Monster-collecting RPG', y: 2004, w: 'Pokémon FireRed and LeafGreen' },
    { t: 'Pokémon Emerald', g: 'RPG', s: 'Monster-collecting RPG', y: 2005, w: 'Pokémon Emerald' },
    { t: 'Mario Kart: Super Circuit', g: 'Racing', s: 'Kart racer', y: 2001, w: 'Mario Kart: Super Circuit' },
    { t: 'Super Mario Advance 4: Super Mario Bros. 3', g: 'Platformer', s: '2D platformer', y: 2003, w: 'Super Mario Advance 4: Super Mario Bros. 3' },
    { t: 'WarioWare, Inc.: Mega Microgames!', g: 'Other', s: 'Microgame collection', y: 2003, w: 'WarioWare, Inc.: Mega Microgames!' },
    { t: 'Wario Land 4', g: 'Platformer', s: '2D platformer', y: 2001, w: 'Wario Land 4' },
    { t: 'The Legend of Zelda: A Link to the Past & Four Swords', g: 'Action-Adventure', s: 'Top-down adventure', y: 2002, w: 'The Legend of Zelda: A Link to the Past and Four Swords' },
    { t: 'Castlevania: Circle of the Moon', g: 'Action-Adventure', s: 'Metroidvania', y: 2001, w: 'Castlevania: Circle of the Moon' },
    { t: 'Astro Boy: Omega Factor', g: "Beat 'em Up", s: 'Action beat ’em up', y: 2004, w: 'Astro Boy: Omega Factor' },
    { t: 'Drill Dozer', g: 'Platformer', s: 'Action-platformer', y: 2005, w: 'Drill Dozer' },
    { t: 'Final Fantasy Tactics Advance', g: 'Strategy', s: 'Tactical RPG', y: 2003, w: 'Final Fantasy Tactics Advance' },
    { t: 'Mother 3', g: 'RPG', s: 'Turn-based RPG', y: 2006, w: 'Mother 3' },
    { t: 'Kirby & the Amazing Mirror', g: 'Platformer', s: '2D platformer', y: 2004, w: 'Kirby & the Amazing Mirror' },
    { t: 'Rhythm Tengoku', g: 'Other', s: 'Rhythm', y: 2006, w: 'Rhythm Tengoku' },
    { t: 'F-Zero: GP Legend', g: 'Racing', s: 'Futuristic racer', y: 2003, w: 'F-Zero: GP Legend' },
    { t: 'Sonic Advance', g: 'Platformer', s: '2D platformer', y: 2001, w: 'Sonic Advance' }
  ],

  nes: [
    { t: 'Super Mario Bros. 3', g: 'Platformer', s: '2D platformer', y: 1988, w: 'Super Mario Bros. 3' },
    { t: 'The Legend of Zelda', g: 'Action-Adventure', s: 'Top-down adventure', y: 1986, w: 'The Legend of Zelda (video game)' },
    { t: 'Metroid', g: 'Action-Adventure', s: 'Metroidvania', y: 1986, w: 'Metroid (video game)' },
    { t: 'Mega Man 2', g: 'Platformer', s: 'Action-platformer', y: 1988, w: 'Mega Man 2' },
    { t: 'Super Mario Bros.', g: 'Platformer', s: '2D platformer', y: 1985, w: 'Super Mario Bros.' },
    { t: 'Castlevania', g: 'Platformer', s: 'Action-platformer', y: 1986, w: 'Castlevania (1986 video game)' },
    { t: 'Contra', g: 'Shooter', s: 'Run-and-gun', y: 1988, w: 'Contra (video game)' },
    { t: 'Punch-Out!!', g: 'Sports', s: 'Boxing', y: 1987, w: "Mike Tyson's Punch-Out!!" },
    { t: 'Final Fantasy', g: 'RPG', s: 'Turn-based RPG', y: 1987, w: 'Final Fantasy (video game)' },
    { t: "Kirby's Adventure", g: 'Platformer', s: '2D platformer', y: 1993, w: "Kirby's Adventure" },
    { t: "Castlevania III: Dracula's Curse", g: 'Platformer', s: 'Action-platformer', y: 1990, w: "Castlevania III: Dracula's Curse" },
    { t: 'DuckTales', g: 'Platformer', s: 'Action-platformer', y: 1989, w: 'DuckTales (video game)' },
    { t: 'River City Ransom', g: "Beat 'em Up", s: "Beat ’em up RPG", y: 1989, w: 'River City Ransom' },
    { t: 'Ninja Gaiden', g: 'Platformer', s: 'Action-platformer', y: 1988, w: 'Ninja Gaiden (NES video game)' },
    { t: 'Super Mario Bros. 2', g: 'Platformer', s: '2D platformer', y: 1988, w: 'Super Mario Bros. 2' },
    { t: 'Zelda II: The Adventure of Link', g: 'Action-Adventure', s: 'Side-scrolling RPG', y: 1987, w: 'Zelda II: The Adventure of Link' },
    { t: 'Tetris', g: 'Puzzle', s: 'Falling-block', y: 1989, w: 'Tetris (NES video game)' },
    { t: 'Dr. Mario', g: 'Puzzle', s: 'Falling-block', y: 1990, w: 'Dr. Mario' },
    { t: 'Blaster Master', g: 'Action-Adventure', s: 'Metroidvania', y: 1988, w: 'Blaster Master' },
    { t: 'Bionic Commando', g: 'Platformer', s: 'Action-platformer', y: 1988, w: 'Bionic Commando (1988 video game)' },
    { t: 'Crystalis', g: 'RPG', s: 'Action RPG', y: 1990, w: 'Crystalis' },
    { t: 'Battletoads', g: "Beat 'em Up", s: "Beat ’em up", y: 1991, w: 'Battletoads (video game)' },
    { t: 'Excitebike', g: 'Racing', s: 'Motocross', y: 1984, w: 'Excitebike' },
    { t: 'Kid Icarus', g: 'Platformer', s: 'Action-platformer', y: 1986, w: 'Kid Icarus (video game)' },
    { t: 'Tecmo Super Bowl', g: 'Sports', s: 'American football', y: 1991, w: 'Tecmo Super Bowl' }
  ],

  snes: [
    { t: 'Super Metroid', g: 'Action-Adventure', s: 'Metroidvania', y: 1994, w: 'Super Metroid' },
    { t: 'The Legend of Zelda: A Link to the Past', g: 'Action-Adventure', s: 'Top-down adventure', y: 1991, w: 'The Legend of Zelda: A Link to the Past' },
    { t: 'Super Mario World', g: 'Platformer', s: '2D platformer', y: 1990, w: 'Super Mario World' },
    { t: 'Chrono Trigger', g: 'RPG', s: 'Turn-based RPG', y: 1995, w: 'Chrono Trigger' },
    { t: 'Final Fantasy VI', g: 'RPG', s: 'Turn-based RPG', y: 1994, w: 'Final Fantasy VI' },
    { t: 'Donkey Kong Country', g: 'Platformer', s: '2D platformer', y: 1994, w: 'Donkey Kong Country' },
    { t: "Super Mario World 2: Yoshi's Island", g: 'Platformer', s: '2D platformer', y: 1995, w: "Super Mario World 2: Yoshi's Island" },
    { t: 'Super Mario Kart', g: 'Racing', s: 'Kart racer', y: 1992, w: 'Super Mario Kart' },
    { t: 'Street Fighter II Turbo', g: 'Fighting', s: '2D fighter', y: 1993, w: 'Street Fighter II Turbo: Hyper Fighting' },
    { t: 'Super Castlevania IV', g: 'Platformer', s: 'Action-platformer', y: 1991, w: 'Super Castlevania IV' },
    { t: 'EarthBound', g: 'RPG', s: 'Turn-based RPG', y: 1994, w: 'EarthBound' },
    { t: 'Mega Man X', g: 'Platformer', s: 'Action-platformer', y: 1993, w: 'Mega Man X (video game)' },
    { t: 'Star Fox', g: 'Shooter', s: 'Rail shooter', y: 1993, w: 'Star Fox (1993 video game)' },
    { t: 'Kirby Super Star', g: 'Platformer', s: '2D platformer', y: 1996, w: 'Kirby Super Star' },
    { t: 'Secret of Mana', g: 'RPG', s: 'Action RPG', y: 1993, w: 'Secret of Mana' },
    { t: 'Super Punch-Out!!', g: 'Sports', s: 'Boxing', y: 1994, w: 'Super Punch-Out!!' },
    { t: 'F-Zero', g: 'Racing', s: 'Futuristic racer', y: 1990, w: 'F-Zero (video game)' },
    { t: 'Teenage Mutant Ninja Turtles IV: Turtles in Time', g: "Beat 'em Up", s: "Beat ’em up", y: 1992, w: 'Teenage Mutant Ninja Turtles IV: Turtles in Time' },
    { t: "Super Ghouls 'n Ghosts", g: 'Platformer', s: 'Action-platformer', y: 1991, w: "Super Ghouls 'n Ghosts" },
    { t: 'Contra III: The Alien Wars', g: 'Shooter', s: 'Run-and-gun', y: 1992, w: 'Contra III: The Alien Wars' },
    { t: 'Final Fantasy IV', g: 'RPG', s: 'Turn-based RPG', y: 1991, w: 'Final Fantasy IV' },
    { t: 'Super Mario RPG: Legend of the Seven Stars', g: 'RPG', s: 'Turn-based RPG', y: 1996, w: 'Super Mario RPG: Legend of the Seven Stars' },
    { t: 'Tetris Attack', g: 'Puzzle', s: 'Match-three', y: 1996, w: 'Tetris Attack' },
    { t: 'ActRaiser', g: 'Platformer', s: 'Action / city-builder', y: 1990, w: 'ActRaiser' },
    { t: "Donkey Kong Country 2: Diddy's Kong Quest", g: 'Platformer', s: '2D platformer', y: 1995, w: "Donkey Kong Country 2: Diddy's Kong Quest" }
  ],

  gen: [
    { t: 'Sonic the Hedgehog 2', g: 'Platformer', s: '2D platformer', y: 1992, w: 'Sonic the Hedgehog 2' },
    { t: 'Streets of Rage 2', g: "Beat 'em Up", s: "Beat ’em up", y: 1992, w: 'Streets of Rage 2' },
    { t: 'Gunstar Heroes', g: 'Shooter', s: 'Run-and-gun', y: 1993, w: 'Gunstar Heroes' },
    { t: 'Sonic the Hedgehog', g: 'Platformer', s: '2D platformer', y: 1991, w: 'Sonic the Hedgehog (1991 video game)' },
    { t: 'Phantasy Star IV: The End of the Millennium', g: 'RPG', s: 'Turn-based RPG', y: 1993, w: 'Phantasy Star IV: The End of the Millennium' },
    { t: 'Sonic the Hedgehog 3', g: 'Platformer', s: '2D platformer', y: 1994, w: 'Sonic the Hedgehog 3' },
    { t: 'Castlevania: Bloodlines', g: 'Platformer', s: 'Action-platformer', y: 1994, w: 'Castlevania: Bloodlines' },
    { t: 'Shining Force II', g: 'Strategy', s: 'Tactical RPG', y: 1993, w: 'Shining Force II' },
    { t: 'Ristar', g: 'Platformer', s: '2D platformer', y: 1995, w: 'Ristar' },
    { t: 'Comix Zone', g: "Beat 'em Up", s: "Beat ’em up", y: 1995, w: 'Comix Zone' },
    { t: 'Contra: Hard Corps', g: 'Shooter', s: 'Run-and-gun', y: 1994, w: 'Contra: Hard Corps' },
    { t: 'Vectorman', g: 'Platformer', s: 'Run-and-gun platformer', y: 1995, w: 'Vectorman' },
    { t: 'Rocket Knight Adventures', g: 'Platformer', s: 'Action-platformer', y: 1993, w: 'Rocket Knight Adventures' },
    { t: 'Shinobi III: Return of the Ninja Master', g: 'Platformer', s: 'Action-platformer', y: 1993, w: 'Shinobi III: Return of the Ninja Master' },
    { t: 'ToeJam & Earl', g: 'Action-Adventure', s: 'Roguelike exploration', y: 1991, w: 'ToeJam & Earl' },
    { t: 'Earthworm Jim', g: 'Platformer', s: 'Action-platformer', y: 1994, w: 'Earthworm Jim (video game)' },
    { t: 'Thunder Force IV', g: 'Shooter', s: 'Side-scrolling shmup', y: 1992, w: 'Thunder Force IV' },
    { t: 'Road Rash II', g: 'Racing', s: 'Combat racer', y: 1992, w: 'Road Rash II' },
    { t: 'Strider', g: 'Platformer', s: 'Action-platformer', y: 1990, w: 'Strider (1989 video game)' },
    { t: 'Beyond Oasis', g: 'Action-Adventure', s: 'Action RPG', y: 1994, w: 'Beyond Oasis' },
    { t: 'Landstalker', g: 'Action-Adventure', s: 'Isometric action RPG', y: 1992, w: 'Landstalker: The Treasures of King Nole' },
    { t: 'Aladdin', g: 'Platformer', s: '2D platformer', y: 1993, w: "Disney's Aladdin (Virgin Games video game)" },
    { t: 'Herzog Zwei', g: 'Strategy', s: 'Real-time strategy', y: 1989, w: 'Herzog Zwei' },
    { t: 'Mutant League Football', g: 'Sports', s: 'American football', y: 1993, w: 'Mutant League Football' },
    { t: 'Ecco the Dolphin', g: 'Action-Adventure', s: 'Aquatic adventure', y: 1992, w: 'Ecco the Dolphin (1992 video game)' }
  ]
};
