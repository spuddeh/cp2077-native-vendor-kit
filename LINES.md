# Lines to pick from

Every line here is already recorded in the game. Copy one whole `{ ... }` into `playerLine` or `vendorLine` in the script, and keep the comma after it:

```js
playerLine: { id: "1864894420329713668", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_foodshop_01\\wat_kab_foodshop_01.scene" },
```

- `playerLine` takes a line from **V says**. Both of V's voices are covered.
- `vendorLine` takes a line from **The vendor answers**. Pick a voice that suits the body.
- Use `null` for either one to keep that person silent.

The speech plays in the player's voice language, and the subtitles in their text language. The vendor's mouth only moves when the game's voices are in English.

## V says

### Any shop

```js
// What do you sell?
{ id: "1783753881832673284", scene: "base\\open_world\\vendors\\santo_domingo\\arroyo\\std_arr_melee_01\\std_arr_melee_01.scene" }

// What're you sellin'?
{ id: "1783754628670443524", scene: "base\\open_world\\vendors\\santo_domingo\\arroyo\\std_arr_clothingshop_01\\std_arr_clothingshop_01.scene" }

// What've you got in stock?
{ id: "1974869276645183488", scene: "base\\open_world\\vendors\\westbrook\\japantown\\wbr_jpn_melee_01\\wbr_jpn_melee_01.scene" }

// Show me what you got.
{ id: "5098784720208949248", scene: "base\\open_world\\vendors\\santo_domingo\\rancho_coronado\\std_rcr_glamdoc_01\\std_rcr_glamdoc_01.scene" }

// Mind if I browse?
{ id: "5101694484215656448", scene: "base\\open_world\\vendors\\pacifica\\west_wind_estate\\pac_wwe_glamdoc_01\\pac_wwe_glamdoc_01.scene" }

// In the mood to browse. Show me what ya got.
{ id: "5088421518325477376", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_glamdoc_01\\wat_kab_glamdoc_01.scene" }

// What've you got for sale?
{ id: "1827117419452461060", scene: "base\\open_world\\vendors\\watson\\little_china\\wat_lch_melee_01\\wat_lch_melee_01.scene" }

// Selling anything interesting?
{ id: "1935700406001119232", scene: "base\\open_world\\vendors\\badlands\\inland_avenue_se5\\bls_ina_se5_melee_01\\bls_ina_se5_melee_01.scene" }

// Can I see whatcha got?
{ id: "1882226031327592452", scene: "base\\open_world\\vendors\\westbrook\\japantown\\wbr_jpn_junk_03\\wbr_jpn_junk_03.scene" }

// Let's see what you've got.
{ id: "1885075933405528068", scene: "base\\open_world\\vendors\\westbrook\\japantown\\wbr_jpn_guns_01\\wbr_jpn_guns_01.scene" }

// Got anything good for me?
{ id: "1935665706255691776", scene: "base\\open_world\\vendors\\badlands\\inland_avenue_se1\\bls_ina_se1_foodshop_03\\bls_ina_se1_foodshop_03.scene" }

// Sell anything that might pique my curiosity?
{ id: "1895107546333335556", scene: "base\\open_world\\vendors\\westbrook\\charter_hill\\wbr_hil_foodshop_02\\wbr_hil_foodshop_02.scene" }
```

### Food and drink

```js
// Got anything tasty and quick?
{ id: "1864894420329713668", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_foodshop_01\\wat_kab_foodshop_01.scene" }

// What's good to eat?
{ id: "1752047456382693376", scene: "base\\open_world\\vendors\\heywood\\glen\\hey_gle_foodshop_01\\hey_gle_foodshop_01.scene" }

// Got anything to chew on?
{ id: "1828462833189695492", scene: "base\\open_world\\vendors\\santo_domingo\\rancho_coronado\\std_rcr_foodshop_01\\std_rcr_foodshop_01.scene" }

// Stomach's rumblin'. Let's see what you've got.
{ id: "1865043788185751556", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_foodshop_03\\wat_kab_foodshop_03.scene" }

// What's on the menu?
{ id: "1824275188568436736", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_foodshop_02\\wat_kab_foodshop_02.scene" }

// Wanna have a look at your menu.
{ id: "1783748166439161884", scene: "base\\open_world\\vendors\\santo_domingo\\arroyo\\std_arr_foodshop_01\\std_arr_foodshop_01.scene" }

// Whatcha got in the way of drink?
{ id: "1863266874029391876", scene: "base\\open_world\\vendors\\heywood\\vista_del_rey\\hey_rey_foodshop_02\\hey_rey_foodshop_02.scene" }

// Need a drink.
{ id: "1865123874008223748", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_foodshop_04\\wat_kab_foodshop_04.scene" }
```

### Guns

```js
// Need some firepower.
{ id: "2019866339292131340", scene: "base\\open_world\\vendors\\badlands\\inland_avenue_se5\\bls_ina_se5_gunsmith_01\\bls_ina_se5_gunsmith_01.scene" }

// Need some new iron.
{ id: "1886574749334712324", scene: "base\\open_world\\vendors\\pacifica\\west_wind_estate\\pac_wwd_guns_01\\pac_wwd_guns_01.scene" }

// What kinda heat're you packin'?
{ id: "1979230741326176256", scene: "base\\open_world\\vendors\\city_center\\downtown\\cct_dtn_guns_01\\cct_dtn_guns_01.scene" }

// Lookin' to buy some new iron, a few dozen pounds.
{ id: "1866067841247891460", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_gunsmith_01\\wat_kab_gunsmith_01.scene" }

// Lookin' for some fresh iron.
{ id: "1828465168125177860", scene: "base\\open_world\\vendors\\santo_domingo\\rancho_coronado\\std_rcr_gunsmith_01\\std_rcr_gunsmith_01.scene" }

// Show me what you got for bold statements.
{ id: "5091728893174247424", scene: "base\\open_world\\vendors\\city_center\\downtown\\cct_dtn_glamdoc_01\\cct_dtn_glamdoc_01.scene" }
```

### Clothes

```js
// Got any nice threads for me?
{ id: "1914297443753414656", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_clothingshop_01\\wat_kab_clothingshop_01.scene" }

// Lookin' for some nice threads. Nothin' tacky.
{ id: "1805670482526367748", scene: "base\\open_world\\vendors\\watson\\little_china\\wat_lch_clothingshop_01\\wat_lch_clothingshop_01.scene" }

// Lookin' to buy some preem streetwear.
{ id: "1885053884790239236", scene: "base\\open_world\\vendors\\pacifica\\coastview\\pac_cvi_clothingshop_01\\pac_cvi_clothingshop_01.scene" }

// Need to change up my style.
{ id: "3378266705506357248", scene: "base\\open_world\\vendors\\westbrook\\japantown\\wbr_jpn_ripdoc_01\\wbr_jpn_ripdoc_01.scene" }

// You sellin' new or used threads?
{ id: "1935645915784589316", scene: "base\\open_world\\vendors\\badlands\\inland_avenue_se1\\bls_ina_se1_clothingshop_01\\bls_ina_se1_clothingshop_01.scene" }
```

### Medicine

```js
// Wanna stock up on some meds.
{ id: "1740407374428479488", scene: "base\\open_world\\vendors\\heywood\\wellsprings\\hey_spr_medicstore_01\\hey_spr_medicstore_01.scene" }

// Need to buy some meds.
{ id: "2277825095508148224", scene: "base\\open_world\\vendors\\watson\\little_china\\wat_lch_medicstore_01\\wat_lch_medicstore_01.scene" }
```

## The vendor answers

### Woman's voice

```js
// Uh-huh. What'll ya have?
{ id: "1979357078392983552", scene: "base\\open_world\\vendors\\watson\\northside\\wat_nid_foodshop_02\\wat_nid_foodshop_02.scene" }

// I figured. What I can get you?
{ id: "1883814451934019596", scene: "base\\open_world\\vendors\\westbrook\\japantown\\wbr_jpn_food_01\\wbr_jpn_food_01.scene" }

// So, you gonna order something?
{ id: "1975038965568557056", scene: "base\\open_world\\vendors\\santo_domingo\\rancho_coronado\\std_rcr_foodshop_01\\std_rcr_foodshop_01.scene" }

// Mhm. Lookin' for somethin' in particular?
{ id: "1828465360090083340", scene: "base\\open_world\\vendors\\santo_domingo\\rancho_coronado\\std_rcr_medicstore_01\\std_rcr_medicstore_01.scene" }

// I'm sure we can find you something.
{ id: "1935671435020644364", scene: "base\\open_world\\vendors\\badlands\\inland_avenue_se1\\bls_ina_se1_gunsmith_02\\bls_ina_se1_gunsmith_02.scene" }

// I dare say we have something for everyone.
{ id: "1974690486451228672", scene: "base\\open_world\\vendors\\santo_domingo\\rancho_coronado\\std_rcr_clothingshop_01\\std_rcr_clothingshop_01.scene" }

// Of course, welcome back. Feel free, have a look around.
{ id: "1974690729720860672", scene: "base\\open_world\\vendors\\santo_domingo\\rancho_coronado\\std_rcr_clothingshop_01\\std_rcr_clothingshop_01.scene" }

// Look no further. I've got you covered.
{ id: "1828465168141955072", scene: "base\\open_world\\vendors\\santo_domingo\\rancho_coronado\\std_rcr_gunsmith_01\\std_rcr_gunsmith_01.scene" }

// Hello, welcome.
{ id: "3221530886981677136", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_netrunner_01\\wat_kab_netrunner_01.scene" }

// You need somethin'? Or you gonna keep fuckin' around?
{ id: "1979365556641648640", scene: "base\\open_world\\vendors\\watson\\northside\\wat_nid_foodshop_02\\wat_nid_foodshop_02.scene" }

// Firearms. Best in all the Badlands.
{ id: "1935671434987089932", scene: "base\\open_world\\vendors\\badlands\\inland_avenue_se1\\bls_ina_se1_gunsmith_02\\bls_ina_se1_gunsmith_02.scene" }
```

### Man's voice

```js
// What can I get you?
{ id: "1895150164235403264", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_foodshop_04\\wat_kab_foodshop_04.scene" }

// Only the good stuff. What can I get you?
{ id: "1974706148871557120", scene: "base\\open_world\\vendors\\heywood\\vista_del_rey\\hey_rey_foodshop_04\\hey_rey_foodshop_04.scene" }

// Can I get you anything?
{ id: "2239056915969785856", scene: "base\\open_world\\vendors\\heywood\\vista_del_rey\\hey_rey_foodshop_01\\elcoyote_barman_default.scene" }

// So... ahem... What'll it be?
{ id: "1976330283104129024", scene: "base\\open_world\\vendors\\heywood\\glen\\hey_gle_foodshop_01\\hey_gle_foodshop_01.scene" }

// All kinds of stuff. Here's our menu.
{ id: "1752047456399470592", scene: "base\\open_world\\vendors\\heywood\\glen\\hey_gle_foodshop_01\\hey_gle_foodshop_01.scene" }

// Depends. What're you cravin'?
{ id: "1863299347220152332", scene: "base\\open_world\\vendors\\heywood\\vista_del_rey\\hey_rey_foodshop_04\\hey_rey_foodshop_04.scene" }

// Sure. Take all the time you need.
{ id: "1751768568268140552", scene: "base\\open_world\\vendors\\heywood\\glen\\hey_gle_gunsmith_01\\hey_gle_gunsmith_01.scene" }

// Sure. Anything you want.
{ id: "1979193755081089024", scene: "base\\open_world\\vendors\\city_center\\downtown\\cct_dtn_food_01\\cct_dtn_food_01.scene" }

// Sure thing.
{ id: "1744239399531356160", scene: "base\\open_world\\vendors\\heywood\\vista_del_rey\\hey_rey_foodshop_01\\elcoyote_barman_default.scene" }

// Browse to your heart's content.
{ id: "1922543696218599436", scene: "base\\open_world\\vendors\\badlands\\inland_avenue_se1\\bls_ina_se1_gunsmith_01\\bls_ina_se1_gunsmith_01.scene" }

// Here is what we have.
{ id: "1865123874008223756", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_foodshop_04\\wat_kab_foodshop_04.scene" }

// Choose whatever you like. As long as you can afford it.
{ id: "1740407374428479496", scene: "base\\open_world\\vendors\\heywood\\wellsprings\\hey_spr_medicstore_01\\hey_spr_medicstore_01.scene" }

// Just tell me what you need.
{ id: "3378215556422062080", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_ripperdoc_02\\wat_kab_ripperdoc_02.scene" }

// Please! I'm sure you will find something you like.
{ id: "1882226031377924100", scene: "base\\open_world\\vendors\\westbrook\\japantown\\wbr_jpn_junk_03\\wbr_jpn_junk_03.scene" }

// New buyer? Welcome, welcome...
{ id: "1974951213682446336", scene: "base\\open_world\\vendors\\westbrook\\japantown\\wbr_jpn_guns_01\\wbr_jpn_guns_01.scene" }

// Good... You buy something?
{ id: "1908245098412785668", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_medicstore_01\\wat_kab_medicstore_01.scene" }
```

## Use any other line

The script accepts any line from the game, as long as it has the line's id and the scene it was recorded for.

1. Search for the words in the [journal archive](https://spuddeh.github.io/cp2077-journal-archive/). It shows the line's id and the name of its scene.
2. Search for that scene name in WolvenKit's Asset Browser, and open the `.scene` file.
3. Look in `screenplayStore` > `lines` for the same id under `locstringId`. If it is not there, try the next scene with a similar name.
4. Put the id and the scene's full path in the setting. Write every `\` twice.

The script checks the line before it writes anything. It says so when the wrong person speaks it, when the scene never plays it, or when there is no mouth animation for it.

A line from a `.scene` under `ep1` needs Phantom Liberty.
