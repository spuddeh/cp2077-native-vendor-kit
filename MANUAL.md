# Making a vendor by hand

This guide builds a complete vendor without a vendor framework. They stand where you choose, show a trade prompt and open the game's own shop screen. They buy, sell, restock and have a map marker.

It uses the same method the base game uses for its own shops. The example is a woman selling fruit, with the id `yourname_fruit_stand`.

It does not cover ripperdocs, because their cyberware screen and chair need more than this guide builds.

## What you need

**To build it**

- [WolvenKit](https://github.com/WolvenKit/WolvenKit) 10 or newer
- [World Builder](https://github.com/justarandomguyintheinternet/CP77_entSpawner) 2.0 or newer, and its requirements
- A text editor

**To play with it**

- Game 2.5 or newer
- [ArchiveXL](https://www.nexusmods.com/cyberpunk2077/mods/4198) and [TweakXL](https://www.nexusmods.com/cyberpunk2077/mods/4197)
- [redscript](https://www.nexusmods.com/cyberpunk2077/mods/1511), only if the map marker has its own title or description (part 7)

## How a vendor works

A vendor is a **person**, a **shop** and a **conversation**. The other files put them in the world.

| Part | What you make | Its job |
| --- | --- | --- |
| 1 | `.yaml` tweak | The person and the shop |
| 2 | `.json` text file | The words players see |
| 3 | World Builder export | Where the vendor stands, and where the marker sits |
| 4 | `.scene` | The prompt, the spoken lines, and opening the shop |
| 5 | `.journal` | The map marker |
| 6 | `.questphase` | Starts the scene and turns the marker on |
| 7 | `.reds` script (optional) | Your own words on the marker |
| 8 | `.xl` | Tells ArchiveXL to load it all |

### Names to choose first

Every part refers to the others by name, so one typo breaks the vendor with no error message. Choose an id that starts with your own name, then use these names everywhere:

| Name | Example |
| --- | --- |
| Id | `yourname_fruit_stand` |
| Person | `Character.yourname_fruit_stand` |
| Shop | `Vendors.yourname_fruit_stand` |
| Start of each text key | `yourname-fruit-stand` |
| Community | `$/mod/#yourname_fruit_stand_community` |
| Entry in the community | `vendor` |
| Spot they stand on | `$/mod/#yourname_fruit_stand_spot` |
| Map marker position | `$/mod/#yourname_fruit_stand_pin` |

**Everything in this guide uses the example's names, so put your own in as you go.** Replace `yourname_fruit_stand` with your id wherever you see it: in file and folder names, in the files you copy, and in World Builder. Replace `yourname-fruit-stand` with the same id written with hyphens.

Never change the id after release. Players would get a new vendor with new stock.

### Know the three project folders

WolvenKit's Project Explorer shows your project as three folders:

| Folder | What goes in it |
| --- | --- |
| **resources** | Files you type yourself: the `.yaml`, the `.reds` and the second `.xl` |
| **raw** | The JSON you copy from this guide |
| **archive** | Finished game files. Converted JSON ends up here. |

### Making a file from JSON

Parts 2, 4, 5 and 6 each give you JSON to copy, and the path of the game file to make from it. For example, part 2 asks for `yourname_fruit_stand\localization\en-us.json`. To make that file:

1. In WolvenKit's Project Explorer, open the **raw** folder. Inside it, make a folder named after your id, such as `yourname_fruit_stand`, and inside that, one named `localization`.
2. In the `localization` folder, make a text file named `en-us.json.json` and paste the JSON into it. The name is always the game file's name with `.json` added to the end, so `map_pin.journal` is saved as `map_pin.journal.json`.
3. Put your own names into the JSON. In JSON, a path has every `\` written twice.
4. Right-click the file and choose **Convert from JSON**. The game file appears in the **archive** folder. Right-clicking a folder instead converts every file inside it.

## 1. The person and the shop

In your project's **resources** folder, make `r6\tweaks\yourname_fruit_stand\yourname_fruit_stand.yaml`:

```yaml
# Who the vendor is. The base is a vanilla shopkeeper: friendly, and never flees or fights.
Character.yourname_fruit_stand:
  $base: Character.wat_kab_junkshop_01
  entityTemplatePath: base\characters\entities\service\service__vendor_wa.ent
  appearanceName: vendors_wa_vendor_wa_01
  affiliation: Factions.Civilian
  displayName: LocKey#yourname-fruit-stand-name
  fullDisplayName: LocKey#yourname-fruit-stand-name
  vendorID: Vendors.yourname_fruit_stand

# What the shop is and what it sells.
Vendors.yourname_fruit_stand:
  $base: Vendors.Foodshop
  vendorType: VendorType.Food
  localizedName: LocKey#yourname-fruit-stand-name
  inGameTimeToRestock: 86400
  itemStock:
    - $type: gamedataVendorItem_Record
      item: Items.money
      quantity:
        - $type: gamedataConstantStatModifier_Record
          modifierType: Additive
          statType: BaseStats.Quantity
          value: 5000
    - $type: gamedataVendorItem_Record
      item: Items.GoodQualityFood1
      quantity:
        - $type: gamedataConstantStatModifier_Record
          modifierType: Additive
          statType: BaseStats.Quantity
          value: 10
    - $type: gamedataVendorItem_Record
      item: Items.GoodQualityDrink3
      quantity:
        - $type: gamedataConstantStatModifier_Record
          modifierType: Additive
          statType: BaseStats.Quantity
          value: 5
    - $type: gamedataVendorItem_Record
      item: Items.LowQualityFood21
      quantity:
        - $type: gamedataRandomStatModifier_Record
          modifierType: Additive
          statType: BaseStats.Quantity
          min: 3
          max: 8
```

**The person**

- `$base` copies a vanilla shopkeeper, who never fights or runs away.
- `entityTemplatePath` is the body. The game's own shopkeepers are `service__vendor_wa.ent` (woman) and `service__vendor_ma.ent` (man), both in `base\characters\entities\service`.
- `appearanceName` is one look from that body. Open the `.ent` in WolvenKit, expand its `appearances` list and copy the `name` of the one you want. Each entry has its own `appearanceName` field too, and that is not the one to copy.
- `affiliation` is the faction the scanner shows, such as `Factions.Animals`, `Factions.TheMox` or `Factions.Zetatech`. Search for `Factions.` in WolvenKit's **Tweak Browser** to see them all.
- `vendorID` is what makes this person a shopkeeper.
- To use a character of your own, make them with the wiki's [custom NPC guide](https://wiki.redmodding.org/cyberpunk-2077-modding/modding-guides/npcs/npv-v-as-custom-npc), then put their `.ent` and appearance here.

**The shop**

| Field | What to put |
| --- | --- |
| `vendorType` | `Armorsmith`, `Clothing`, `Food`, `Gunsmith`, `Junk`, `Kiosk`, `Market`, `Medical` or `TechJunk`, after `VendorType.`. **Without it, the shop opens empty.** |
| `inGameTimeToRestock` | Seconds of game time. `86400` is one day. |
| `Items.money` | The eddies the vendor has to spend. |
| `itemStock` | One block per item. `gamedataConstantStatModifier_Record` with `value` is an exact number. `gamedataRandomStatModifier_Record` with `min` and `max` rolls a new number at each restock. |

**Finding item ids.** Search for `Items.` in WolvenKit's **Tweak Browser**, or use one of the lists on the wiki's [Equipment Databases](https://wiki.redmodding.org/cyberpunk-2077-modding/for-mod-creators-theory/references-lists-and-overviews/equipment/equipment-databases) page. Items added by a mod work too, but players then need that mod.

**Selling what an existing shop sells.** Put that shop after `$base` in place of `Vendors.Foodshop`, and delete `itemStock` with everything under it. Your vendor then has that shop's items and money. The wiki lists every [vendor id](https://wiki.redmodding.org/cyberpunk-2077-modding/for-mod-creators-theory/references-lists-and-overviews/cheat-sheet-tweak-ids/cheat-sheet-vendor-ids):

```yaml
Vendors.yourname_fruit_stand:
  $base: Vendors.wbr_hil_clothingshop_01
  vendorType: VendorType.Clothing
  localizedName: LocKey#yourname-fruit-stand-name
  inGameTimeToRestock: 86400
```

For a shop that sells but never buys, add this line to the shop:

```yaml
  customerInverseFilterTags: [NoSell]
```

Taking away the vendor's money is not enough, because they can spend what V has just paid them.

## 2. The words

Make `yourname_fruit_stand\localization\en-us.json` from this JSON:

```json
{
  "Header": {
    "WolvenKitVersion": "10.0.0",
    "WKitJsonVersion": "0.0.9",
    "GameVersion": 2500,
    "DataType": "CR2W"
  },
  "Data": {
    "Version": 195,
    "BuildVersion": 0,
    "RootChunk": {
      "$type": "JsonResource",
      "root": {
        "HandleId": "0",
        "Data": {
          "$type": "localizationPersistenceOnScreenEntries",
          "entries": [
            {
              "$type": "localizationPersistenceOnScreenEntry",
              "femaleVariant": "Fruit Stand",
              "maleVariant": "",
              "primaryKey": "0",
              "secondaryKey": "yourname-fruit-stand-name"
            },
            {
              "$type": "localizationPersistenceOnScreenEntry",
              "femaleVariant": "Juice Bar Fruit Stand",
              "maleVariant": "",
              "primaryKey": "0",
              "secondaryKey": "yourname-fruit-stand-marker-title"
            },
            {
              "$type": "localizationPersistenceOnScreenEntry",
              "femaleVariant": "Fresh fruit, sold at the front counter.",
              "maleVariant": "",
              "primaryKey": "0",
              "secondaryKey": "yourname-fruit-stand-marker-description"
            }
          ]
        }
      }
    },
    "EmbeddedFiles": []
  }
}
```

Each `secondaryKey` is a name you make up, and `femaleVariant` is the text. The `.yaml` uses the first key as `LocKey#yourname-fruit-stand-name`. The two `marker` entries are for part 7, so delete them if you skip it.

## 3. The place

This part is done in game with World Builder. The wiki explains [AI spots](https://wiki.redmodding.org/cyberpunk-2077-modding/modding-guides/world-editing/ai-and-npcs/placing-aispot-nodes), [communities](https://wiki.redmodding.org/cyberpunk-2077-modding/modding-guides/world-editing/ai-and-npcs/creating-communities) and [exporting](https://wiki.redmodding.org/cyberpunk-2077-modding/modding-guides/world-editing/object-spawner/exporting-from-object-spawner) in more detail.

You need two groups, because the map marker must stay loaded wherever V is.

**Group 1: the vendor**

Put part 1 into the game first, so World Builder can show your own vendor on the spot:

- **Without a mod manager:** choose **Build > Install** in WolvenKit.
- **With Mod Organizer 2:** choose **Build > Create Zip**, then install that zip in MO2. **Install** writes to the game folder instead.

Then start the game. The vendor's name will not show until part 8.

**Place the spot**

1. Spawn an **AI > AI Spot** where the vendor should stand.
2. Pick a workspot from `base\workspots\common\ground`. `generic__` files fit normal bodies, and `big__` files fit big ones. `generic__stand_ground__stand_around__01` is a good start.
3. Turn the spot to face the customer, and leave **Is Infinite** ticked.
4. Open **World Node** and set its **Node Ref** to `$/mod/#yourname_fruit_stand_spot`.

**Preview your vendor on it**

1. Open the spot's **Previewing Options**.
2. Under **NPC Record**, type `Character.yourname_fruit_stand` and choose **Use custom**. A new vendor is not in the list.
3. Set **NPC Appearance** to the look you used in the `.yaml`. Do this after the record, because changing the record resets it.

A red triangle that says "Unsupported rig for this record" is normal for a new vendor. The preview still works.

**Make the community**

1. Spawn an **AI > Community - Streamable** in the same place. Leave **Area Type** on **Streamable**.
2. Set **CommunityID (NodeRef)** to `$/mod/#yourname_fruit_stand_community`.
3. In the **Spawned** tab, select the AI Spot and the community, then press **Ctrl+G** to put them in one group.

**Add the spot to the community**

1. Select only the AI Spot and press **Add To Community**.
2. Choose your community. If it is not in the list, the two are not in the same group.
3. Choose `+ [Entry]`, `+ [Phase]` and `+ [Period]`.
4. Leave **Marking** empty and **Link Type** on **NodeRef**.
5. Press **Add To Community**.

**Check the community**

1. Select the community. Rename its entry from `entry_1` to `vendor`.
2. Rename its phase from `phase_1` to `default`.
3. Check the rest against this table:

| Field | Value |
| --- | --- |
| Character record | `Character.yourname_fruit_stand` |
| Active On Start | Ticked. Press the cog on the entry to see it. |
| Appearances | Your look from the `.yaml`. **With an empty list, nobody spawns.** |
| Hour | `Day`. With only one period, the vendor is there day and night. |
| Quantity | `1` |
| Spot | `$/mod/#yourname_fruit_stand_spot` |

**Group 2: the map marker**

1. Spawn a **Meta > Static Marker** in the same place. Open **World Node** and set its **Node Ref** to `$/mod/#yourname_fruit_stand_pin`. Select it alone and press **Ctrl+G** to give it a group of its own.

**Export**

1. Save both groups. In the **Projects** tab, find each one under **No Project** and press **Add to Export**. Then open the **Export** tab and set **Project Name** to your id.
2. Set **Sector Category** to **AlwaysLoaded** for the marker group. Use **Interior** or **Exterior** for the vendor group.
3. Press **Full export**. In WolvenKit, choose **File > Import > Import WorldBuilder .json** and pick `yourname_fruit_stand_exported.json`. It is in `bin\x64\plugins\cyber_engine_tweaks\mods\entSpawner\export` in the game folder, or in the same place inside MO2's `overwrite` folder.

The import adds the sectors, `yourname_fruit_stand\all.streamingblock` and `yourname_fruit_stand.xl`. One extra sector, ending in `_always_loaded`, holds the list of who the community spawns. Keep it.

Remove or hide the World Builder groups in game before testing, or you will see two of everything.

## 4. The conversation

The quickest way to a working scene is to cut down a vanilla one. This uses the Kabuki junk shop, which already shows a prompt, plays V's line and opens a shop.

### Copy the scene

1. In the Asset Browser, find `base\open_world\vendors\watson\kabuki\wat_kab_junkshop_01\wat_kab_junkshop_01.scene` and add it to your project. A search finds a second file with the same name under `versions\gold`. Do not use that one.
2. Select it in the Project Explorer, press **F2** and change the whole path to `yourname_fruit_stand\quest\trade.scene`. Check that no copy is left at the old path, or your mod will change the vanilla shop too.

### Working in the scene file

The graph is for nodes and wires. Everything else is in the **scnSceneResource** tab, which shows the whole file as a tree.

- **Follow a path:** `actors` > 0 > `voicetagId` means open `actors`, then its first entry, then `voicetagId`. Lists count from 0, so the second entry is 1.
- **Find a line:** look at its `itemId`. V's line is `1`, and the vendor's is `257`. These are not positions in the list.
- **Delete an entry:** left-click it first, then right-click and choose **Delete Item in Array/Buffer**. Shift-click selects several.
- **Empty a list:** select the list and click the red bin in the right pane twice.
- **Set an id:** `locstringId` and `variantId` open to a field named `ruid`, and `voicetagId` opens to one named `id`. The tree can still show `0` afterwards. The number is saved.
- **No box to type in:** drag the divider to make the right pane wider.

### Cut the graph down

3. Open the scene's graph. Keep these four nodes and delete the rest with right-click > **Destroy Node**. Drag a box around several to delete them together. The number in brackets is the node's id.

   | Node | Shown as | What it does |
   | --- | --- | --- |
   | 4 | Start | Where the scene begins |
   | 5 | Choice | Shows the prompt |
   | 6 | Section | Plays the lines |
   | 8 | UIManager | Opens the shop screen |

4. Connect them in a loop: **4 > 5 > 6 > 8 > 5**. The wires from 6 to 8 and from 8 to 5 are already there, so draw 4 to 5 and 5 to 6. Leave from the first output of node 5, and enter node 8 through **In**, not `CutDestination`. The way back from 8 to 5 is what lets V trade again.
5. In node 5, delete the second entry in `options`. It is the "Who are you?" question.
6. In node 6, open `events`. Delete everything except the two `scnDialogLineEvent` entries whose `screenplayLineId` is `1` (V) and `257` (the vendor). In the list, they are the entries numbered 1 and 2.

### Point it at your vendor

7. The community and its entry are named in three places. Set all three:

   | Where | Field | Value |
   | --- | --- | --- |
   | `actors` > 0 | `acquisitionPlan` | `community` |
   | `actors` > 0 > `communityParams` | `entryName` | `vendor` |
   | | `reference` | `$/mod/#yourname_fruit_stand_community` |
   | `debugSymbols` > `performersDebugSymbols` > 0 > `entityRef` | `names` > 0 | `vendor` |
   | | `reference` | `$/mod/#yourname_fruit_stand_community` |
   | Node 8 > `questNode` > `type` > `objectRef` | `names` > 0 | `vendor` |
   | | `reference` | `$/mod/#yourname_fruit_stand_community` |

8. In `actors` > 0 > `spawnSetParams`, clear `entryName` and `reference`. They still name the junk shop.
9. In node 8 > `questNode` > `type`, set `vendorId` to `Vendors.yourname_fruit_stand`.
10. In `entryPoints` > 0, set `name` to `start`.

### Clear out what is left

11. Empty these lists. They belong to the nodes you deleted:
    - `workspots` and `workspotInstances`
    - `actors` > 0 > `bodyCinematicAnimSets`
    - `resouresReferences` > `cinematicAnimNames` and `cinematicAnimSets` (the game spells it `resoures`)
    - `debugSymbols` > `sceneEventsDebugSymbols`, `sceneNodesDebugSymbols` and `workspotsDebugSymbols`
12. In `notablePoints`, delete the entry for node 100 if it is still there.
13. In `screenplayStore`, keep only the lines whose `itemId` is `1` or `257`, and the option whose `itemId` is `2`.

**Keep `lipsyncAnimSets`, `performersDebugSymbols` and every `voicetagId`.** Without them, the game crashes when V speaks.

### Choose what V says

**For a vendor who does not answer,** delete the line whose `itemId` is `257` and its event, and skip the next section.

**For nobody speaking,** do the same, then delete node 6 as well, connect node 5 straight to node 8, and go to **Choose the prompt**.

Pick one of these recorded lines. To use any other, see **Use a different line**.

| Line | Id | Animation | Duration |
| --- | --- | --- | --- |
| What do you sell? | `1783753881832673284` | `18C12AB46D5C5004` | `764` |
| Show me what you got. | `5098784720208949248` | `46C285B0423E7000` | `1990` |
| Mind if I browse? | `5101694484215656448` | `46CCDC1A7C3E7000` | `1930` |
| Got anything tasty and quick? | `1864894420329713668` | `19E16F983B5C5004` | `1845` |
| What's on the menu? | `1824275188568436736` | `1951209E5B2E3000` | `1558` |
| Need some firepower. | `2019866339292131340` | `1C0801BBDF46B00C` | `1375` |
| Got any nice threads for me? | `1914297443753414656` | `1A90F361F95C5000` | `2142` |
| Wanna stock up on some meds. | `1740407374428479488` | `18272B493547A000` | `2283` |

Then set these in your scene:

| Where | Field | Value |
| --- | --- | --- |
| `screenplayStore` > `lines`, the line whose `itemId` is `1` | `locstringId` > `ruid` | The id from the table above |
| | `femaleLipsyncAnimationName` | `f_` and the animation, such as `f_19E16F983B5C5004` |
| | `maleLipsyncAnimationName` | `m_` and the animation, such as `m_19E16F983B5C5004` |
| Node 6, the event whose `screenplayLineId` is `1` | `startTime` | `0` |
| | `duration` | The duration |

### Choose what the vendor answers

Pick a line with a voice that suits the body.

**Woman's voice**

| Line | Id | Animation | Duration | Voice tag | Mouth file |
| --- | --- | --- | --- | --- | --- |
| Uh-huh. What'll ya have? | `1979357078392983552` | `1B7816C69544D000` | `1748` | `1624173162027037172` | `base\localization\en-us\lipsync\base\open_world\vendors\watson\northside\wat_nid_foodshop_02\wat_nid_foodshop_02\gang_mls_f_05_enus_30.anims` |
| I'm sure we can find you something. | `1935671435020644364` | `1ADCE2EA1E46B00C` | `2894` | `1624173162010260900` | `base\localization\en-us\lipsync\base\open_world\vendors\badlands\inland_avenue_se1\bls_ina_se1_gunsmith_02\bls_ina_se1_gunsmith_02\civ_mid_f_38_afam_30.anims` |
| Look no further. I've got you covered. | `1828465168141955072` | `19600361FF46B000` | `2541` | `1624173162010259824` | `base\localization\en-us\lipsync\base\open_world\vendors\santo_domingo\rancho_coronado\std_rcr_gunsmith_01\std_rcr_gunsmith_01\civ_low_f_107_bra_25.anims` |
| Of course, welcome back. Feel free, have a look around. | `1974690729720860672` | `1B6782C19E44D000` | `3349` | `1624173162010260960` | `base\localization\en-us\lipsync\base\open_world\vendors\santo_domingo\rancho_coronado\std_rcr_clothingshop_01\std_rcr_clothingshop_01\civ_mid_f_53_chn_30.anims` |

**Man's voice**

| Line | Id | Animation | Duration | Voice tag | Mouth file |
| --- | --- | --- | --- | --- | --- |
| What can I get you? | `1895150164235403264` | `1A4CED088F464000` | `1837` | `1624173162010260748` | `base\localization\en-us\lipsync\base\open_world\vendors\watson\kabuki\wat_kab_foodshop_04\wat_kab_foodshop_04\civ_low_m_99_jap_30.anims` |
| Can I get you anything? | `2239056915969785856` | `1F12BA66EC42C000` | `1530` | `1624173162027037464` | `base\localization\en-us\lipsync\base\open_world\vendors\heywood\vista_del_rey\hey_rey_foodshop_01\elcoyote_barman_default\gang_val_m_13_mex_40.anims` |
| Sure. Take all the time you need. | `1751768568268140552` | `184F883B48513008` | `2660` | `1624173162010260272` | `base\localization\en-us\lipsync\base\open_world\vendors\heywood\glen\hey_gle_gunsmith_01\hey_gle_gunsmith_01\civ_low_m_05_enus_40.anims` |
| Here is what we have. | `1865123874008223756` | `19E24048145C500C` | `1814` | `1624173162010260748` | `base\localization\en-us\lipsync\base\open_world\vendors\watson\kabuki\wat_kab_foodshop_04\wat_kab_foodshop_04\civ_low_m_99_jap_30.anims` |

1. Set the line whose `itemId` is `257` and its event the same way as V's. The one difference is `startTime`: use V's duration plus `200`, which leaves a short pause.
2. Set `actors` > 0 > `voicetagId` > `id` to the voice tag.
3. Set `resouresReferences` > `lipsyncAnimSets` > 0 > `asyncRefLipsyncAnimSet` to the mouth file.
4. Make `yourname_fruit_stand\localization\en-us.lipmap` from this JSON, which moves the vendor's mouth. **It holds the example's values, and putting your id in does not change them.** Set the four fields in the table below it before you convert it:

```json
{
  "Header": {
    "WolvenKitVersion": "10.0.0",
    "WKitJsonVersion": "0.0.9",
    "GameVersion": 2500,
    "DataType": "CR2W"
  },
  "Data": {
    "Version": 195,
    "BuildVersion": 0,
    "RootChunk": {
      "$type": "animLipsyncMapping",
      "languageCodeName": {"$type": "CName", "$storage": "string", "$value": "en-us"},
      "sceneEntries": [
        {
          "$type": "animLipsyncMappingSceneEntry",
          "actorVoiceTags": ["1624173162027037172"],
          "animSets": [
            {
              "DepotPath": {
                "$type": "ResourcePath",
                "$storage": "string",
                "$value": "base\\localization\\en-us\\lipsync\\base\\open_world\\vendors\\watson\\northside\\wat_nid_foodshop_02\\wat_nid_foodshop_02\\gang_mls_f_05_enus_30.anims"
              },
              "Flags": "Soft"
            }
          ]
        }
      ],
      "scenePaths": ["16334636388992445705"],
      "scenePreviewPaths": ["14338123380664030019"]
    },
    "EmbeddedFiles": []
  }
}
```

| Field | Value |
| --- | --- |
| `actorVoiceTags` | The voice tag |
| `animSets` | The mouth file |
| `scenePaths` | The hash of your scene's path, `yourname_fruit_stand\quest\trade.scene` |
| `scenePreviewPaths` | The hash of the same path ending in `.scenepreview` |

To get a hash, open **Tools > Hash Tool**, paste in the path and copy the depot path hash.

### Set the length

In node 6, set `sectionDuration` > `stu` to the last line's `startTime` plus its `duration`, plus `200`. The shop opens when that time is up. All times are in thousandths of a second.

For example, V's line lasts `1845` and the vendor's lasts `1748`:

- The vendor's `startTime` is 1845 + 200 = `2045`.
- `stu` is 2045 + 1748 + 200 = `3993`.

### Choose the prompt

The prompt is `screenplayStore` > `options` > 0 > `locstringId` > `ruid`. It is already set to `1865109678755434496`, "What're you selling?". The id of any other spoken line works too, and the game's own lines are already translated.

To write your own words, make up a random 18-digit number. This is your prompt's id. The example uses `440015064513747210`.

1. Set that `ruid` to your id.
2. In `locStore` > `vpEntries`, add an entry. Set `content` to your words, and `variantId` > `ruid` to another made-up number. Note the entry's position in the list, counting from 0. In this scene, the first one you add is `39`.
3. In `locStore` > `vdEntries`, add an entry with these values:

   | Field | Value |
   | --- | --- |
   | `localeId` | `en_us` |
   | `locstringId` > `ruid` | Your prompt's id |
   | `signature` > `val` | `3` |
   | `variantId` > `ruid` | The same number as in step 2 |
   | `vpeIndex` | The position from step 2 |

4. Make `yourname_fruit_stand\localization\trade_lines.json`, which holds the words. **Set `stringId` to your prompt's id, and both variants to your words.** Putting your id in does not change them:

```json
{
  "Header": {
    "WolvenKitVersion": "10.0.0",
    "WKitJsonVersion": "0.0.9",
    "GameVersion": 2500,
    "DataType": "CR2W"
  },
  "Data": {
    "Version": 195,
    "BuildVersion": 0,
    "RootChunk": {
      "$type": "JsonResource",
      "root": {
        "HandleId": "0",
        "Data": {
          "$type": "localizationPersistenceSubtitleEntries",
          "entries": [
            {
              "$type": "localizationPersistenceSubtitleEntry",
              "femaleVariant": "What fruit do you have?",
              "maleVariant": "What fruit do you have?",
              "stringId": "440015064513747210"
            }
          ]
        }
      }
    },
    "EmbeddedFiles": []
  }
}
```

5. Make `yourname_fruit_stand\localization\subtitles.json`, which tells the game about that file:

```json
{
  "Header": {
    "WolvenKitVersion": "10.0.0",
    "WKitJsonVersion": "0.0.9",
    "GameVersion": 2500,
    "DataType": "CR2W"
  },
  "Data": {
    "Version": 195,
    "BuildVersion": 0,
    "RootChunk": {
      "$type": "JsonResource",
      "root": {
        "HandleId": "0",
        "Data": {
          "$type": "localizationPersistenceSubtitleMap",
          "entries": [
            {
              "$type": "localizationPersistenceSubtitleMapEntry",
              "subtitleFile": {
                "DepotPath": {
                  "$type": "ResourcePath",
                  "$storage": "string",
                  "$value": "yourname_fruit_stand\\localization\\trade_lines.json"
                },
                "Flags": "Soft"
              },
              "subtitleGroup": {"$type": "CName", "$storage": "string", "$value": "open_world"}
            }
          ]
        }
      }
    },
    "EmbeddedFiles": []
  }
}
```

### Use a different line

Any recorded line works, but you have to look up its values. The other shops in `base\open_world\vendors` are a good place to look. Use what you find in **Choose what V says** or **Choose what the vendor answers**, in place of a row from the table. Open the `.scene` the line comes from, then find:

- **Id and animation:** `screenplayStore` > `lines`. Note the line's `itemId` too.
- **Duration:** the `scnDialogLineEvent` in a section node whose `screenplayLineId` is that `itemId`. If it is `0`, the line is never played there, so pick another.
- **Voice tag:** the speaker's `voicetagId` in `actors`. V's lines do not need it.

A vendor's line also needs its mouth file:

1. Get the hash of that scene's path from the Hash Tool.
2. Add `base\localization\en-us.lipmap` to your project, open it, and find the hash in `scenePaths`. Note its position in the list.
3. Go to the same position in `sceneEntries`. Find the voice tag in `actorVoiceTags`, then copy the path at the same position in `animSets`.
4. **Delete that lipmap from your project.** Leaving it in would replace the game's own.

## 5. The map marker

Make `yourname_fruit_stand\journal\map_pin.journal` from this JSON:

```json
{
  "Header": {
    "WolvenKitVersion": "10.0.0",
    "WKitJsonVersion": "0.0.9",
    "GameVersion": 2500,
    "DataType": "CR2W"
  },
  "Data": {
    "Version": 195,
    "BuildVersion": 0,
    "RootChunk": {
      "$type": "gameJournalResource",
      "entry": {
        "HandleId": "0",
        "Data": {
          "$type": "gameJournalRootFolderEntry",
          "id": "",
          "entries": [
            {
              "HandleId": "1",
              "Data": {
                "$type": "gameJournalPrimaryFolderEntry",
                "id": "points_of_interest",
                "entries": [
                  {
                    "HandleId": "2",
                    "Data": {
                      "$type": "gameJournalPointOfInterestGroup",
                      "id": "service_points",
                      "entries": [
                        {
                          "HandleId": "3",
                          "Data": {
                            "$type": "gameJournalPointOfInterestMappin",
                            "id": "yourname_fruit_stand",
                            "dynamicEntityRef": {
                              "$type": "gameEntityReference",
                              "names": [{"$type": "CName", "$storage": "string", "$value": "vendor"}],
                              "reference": {
                                "$type": "NodeRef",
                                "$storage": "string",
                                "$value": "$/mod/#yourname_fruit_stand_community"
                              },
                              "type": "EntityRef"
                            },
                            "mappinData": {
                              "$type": "gamemappinsPointOfInterestMappinData",
                              "active": 1,
                              "dynamicMappinDef": {
                                "$type": "TweakDBID",
                                "$storage": "string",
                                "$value": "Mappins.DynamicPointOfInterestMappinDefinition"
                              },
                              "dynamicMappinRadius": 30,
                              "slotName": {"$type": "CName", "$storage": "string", "$value": "UI_Interaction"},
                              "slotOffset": {"$type": "Vector3", "X": 0, "Y": 0, "Z": 0.5},
                              "staticMappinDef": {
                                "$type": "TweakDBID",
                                "$storage": "string",
                                "$value": "Mappins.StaticPointOfInterestMappinDefinition"
                              },
                              "typedVariant": {
                                "HandleId": "4",
                                "Data": {"$type": "gamemappinsCommonVariant", "variant": "ServicePointFoodVariant"}
                              }
                            },
                            "offset": {"$type": "Vector3", "X": 0, "Y": 0, "Z": 2},
                            "staticNodeRef": {"$type": "NodeRef", "$storage": "string", "$value": "$/mod/#yourname_fruit_stand_pin"}
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          ]
        }
      }
    },
    "EmbeddedFiles": []
  }
}
```

Change `variant` to choose the icon:

| Icon | `variant` | Title and description in the game |
| --- | --- | --- |
| Bar | `ServicePointBarVariant` | Title only |
| Clothes | `ServicePointClothesVariant` | Title only |
| Food | `ServicePointFoodVariant` | Title only |
| Guns | `ServicePointGunsVariant` | Title only |
| Medicine | `ServicePointMedsVariant` | Title only |
| Melee weapons | `ServicePointMeleeTrainerVariant` | Title only |
| Junk | `ServicePointJunkVariant` | Both |
| Tech | `ServicePointTechVariant` | Both |
| Black market | `Zzz14_ServicePointBlackMarketVariant` | Both |
| Netrunner | `ServicePointNetTrainerVariant` | Both |
| Autofixer | `Zzz01_CarForPurchaseVariant` | About buying vehicles, so write your own |

The folder names `points_of_interest` and `service_points` must stay as they are. ArchiveXL uses them to add your marker to the game's own list of shops.

## 6. The starter

Make `yourname_fruit_stand\quest\vendor.questphase` from this JSON:

```json
{
  "Header": {
    "WolvenKitVersion": "10.0.0",
    "WKitJsonVersion": "0.0.9",
    "GameVersion": 2500,
    "DataType": "CR2W"
  },
  "Data": {
    "Version": 195,
    "BuildVersion": 0,
    "RootChunk": {
      "$type": "questQuestPhaseResource",
      "graph": {
        "HandleId": "0",
        "Data": {
          "$type": "questGraphDefinition",
          "nodes": [
            {
              "HandleId": "1",
              "Data": {
                "$type": "questInputNodeDefinition",
                "id": 1,
                "socketName": {"$type": "CName", "$storage": "string", "$value": "In1"},
                "sockets": [
                  {
                    "HandleId": "2",
                    "Data": {
                      "$type": "questSocketDefinition",
                      "connections": [],
                      "name": {"$type": "CName", "$storage": "string", "$value": "CutDestination"},
                      "type": "CutDestination"
                    }
                  },
                  {
                    "HandleId": "3",
                    "Data": {
                      "$type": "questSocketDefinition",
                      "connections": [
                        {
                          "HandleId": "4",
                          "Data": {
                            "$type": "graphGraphConnectionDefinition",
                            "destination": {
                              "HandleId": "5",
                              "Data": {
                                "$type": "questSocketDefinition",
                                "connections": [{"HandleRefId": "4"}],
                                "name": {"$type": "CName", "$storage": "string", "$value": "start"},
                                "type": "Input"
                              }
                            },
                            "source": {"HandleRefId": "3"}
                          }
                        },
                        {
                          "HandleId": "6",
                          "Data": {
                            "$type": "graphGraphConnectionDefinition",
                            "destination": {
                              "HandleId": "7",
                              "Data": {
                                "$type": "questSocketDefinition",
                                "connections": [{"HandleRefId": "6"}],
                                "name": {"$type": "CName", "$storage": "string", "$value": "Active"},
                                "type": "Input"
                              }
                            },
                            "source": {"HandleRefId": "3"}
                          }
                        }
                      ],
                      "name": {"$type": "CName", "$storage": "string", "$value": "Out"},
                      "type": "Output"
                    }
                  }
                ]
              }
            },
            {
              "HandleId": "8",
              "Data": {
                "$type": "questSceneNodeDefinition",
                "id": 2,
                "interruptionOperations": [
                  {
                    "HandleId": "9",
                    "Data": {"$type": "scnToggleInterruption_InterruptionOperation", "enable": 1}
                  }
                ],
                "sceneFile": {
                  "DepotPath": {
                    "$type": "ResourcePath",
                    "$storage": "string",
                    "$value": "yourname_fruit_stand\\quest\\trade.scene"
                  },
                  "Flags": "Soft"
                },
                "sceneLocation": {
                  "$type": "scnWorldMarker",
                  "nodeRef": {"$type": "NodeRef", "$storage": "string", "$value": "$/mod/#yourname_fruit_stand_spot"},
                  "type": "NodeRef"
                },
                "sockets": [
                  {
                    "HandleId": "10",
                    "Data": {
                      "$type": "questSocketDefinition",
                      "connections": [],
                      "name": {"$type": "CName", "$storage": "string", "$value": "CutDestination"},
                      "type": "CutDestination"
                    }
                  },
                  {"HandleRefId": "5"}
                ]
              }
            },
            {
              "HandleId": "11",
              "Data": {
                "$type": "questJournalNodeDefinition",
                "id": 3,
                "sockets": [
                  {
                    "HandleId": "12",
                    "Data": {
                      "$type": "questSocketDefinition",
                      "connections": [],
                      "name": {"$type": "CName", "$storage": "string", "$value": "CutDestination"},
                      "type": "CutDestination"
                    }
                  },
                  {"HandleRefId": "7"},
                  {
                    "HandleId": "13",
                    "Data": {
                      "$type": "questSocketDefinition",
                      "connections": [],
                      "name": {"$type": "CName", "$storage": "string", "$value": "Failed"},
                      "type": "Input"
                    }
                  },
                  {
                    "HandleId": "14",
                    "Data": {
                      "$type": "questSocketDefinition",
                      "connections": [],
                      "name": {"$type": "CName", "$storage": "string", "$value": "Inactive"},
                      "type": "Input"
                    }
                  },
                  {
                    "HandleId": "15",
                    "Data": {
                      "$type": "questSocketDefinition",
                      "connections": [],
                      "name": {"$type": "CName", "$storage": "string", "$value": "Succeeded"},
                      "type": "Input"
                    }
                  },
                  {
                    "HandleId": "16",
                    "Data": {
                      "$type": "questSocketDefinition",
                      "connections": [],
                      "name": {"$type": "CName", "$storage": "string", "$value": "Out"},
                      "type": "Output"
                    }
                  }
                ],
                "type": {
                  "HandleId": "17",
                  "Data": {
                    "$type": "questJournalEntry_NodeType",
                    "path": {
                      "HandleId": "18",
                      "Data": {
                        "$type": "gameJournalPath",
                        "className": {"$type": "CName", "$storage": "string", "$value": "gameJournalPointOfInterestMappin"},
                        "editorPath": "",
                        "fileEntryIndex": -1,
                        "realPath": "points_of_interest/service_points/yourname_fruit_stand"
                      }
                    },
                    "sendNotification": 0
                  }
                }
              }
            }
          ]
        }
      }
    },
    "EmbeddedFiles": []
  }
}
```

It has three nodes. The first runs when a save loads. It starts the second, which plays your scene, and the third, which turns the marker on.

These values must match the other parts:

| Field | Must match |
| --- | --- |
| `sceneFile` | The path of your scene |
| `sceneLocation` > `nodeRef` | The spot from part 3 |
| The socket named `start` | The scene's entry point name |
| `realPath` | The ids in the journal, joined with `/` |

`sendNotification` stays at `0`. Its default is `1`, which is meant for announcing new journal entries.

**For a vendor with no marker,** open the finished file's graph and delete the journal node. Then skip parts 5 and 7, and leave out the marker group in part 3.

## 7. Your own words on the marker

The map takes a shop's title and description from its icon, so your own words need a small script. Skip this part to keep the game's words.

In **resources**, make `r6\scripts\yourname_fruit_stand\yourname_fruit_stand.reds`:

```swift
module yourname_fruit_stand

// The map's tooltip takes its words from the icon. This replaces them for this vendor's marker only.
@wrapMethod(WorldMapTooltipController)
public func SetData(const data: script_ref<WorldMapTooltipData>, menu: ref<WorldMapMenuGameController>) -> Void {
  wrappedMethod(data, menu);
  let entry: wref<JournalEntry> = Deref(data).journalEntry;
  if !IsDefined(entry) || NotEquals(entry.GetId(), "yourname_fruit_stand") {
    return;
  }
  inkTextRef.SetText(this.m_titleText, GetLocalizedTextByKey(n"yourname-fruit-stand-marker-title"));
  inkTextRef.SetText(this.m_descText, GetLocalizedTextByKey(n"yourname-fruit-stand-marker-description"));
  inkWidgetRef.SetVisible(this.m_descText, true);
  inkWidgetRef.SetVisible(this.m_lineBreak, true);
}
```

- The `module` name must be unique to your mod.
- The id in `NotEquals` is the marker's id from part 5.
- The two `n"..."` names are the marker keys from part 2.

## 8. The loader

World Builder's import made `yourname_fruit_stand.xl`, which loads the sectors. Importing again overwrites that file, so put the rest in a second one.

In **resources**, make `archive\pc\mod\yourname_fruit_stand_vendor.xl`:

```yaml
quest:
  phases:
    - path: yourname_fruit_stand\quest\vendor.questphase
      parent: cyberpunk2077.quest

localization:
  onscreens:
    en-us: yourname_fruit_stand\localization\en-us.json
  subtitles:
    en-us: yourname_fruit_stand\localization\subtitles.json
  lipmaps:
    en-us: yourname_fruit_stand\localization\en-us.lipmap

journal:
  - yourname_fruit_stand\journal\map_pin.journal
```

Remove the lines for anything you did not make: `subtitles` without your own prompt, `lipmaps` without a vendor line, `journal` without a marker.

## Test it

Install the mod again, the same way as in part 3. Then start the game and load a save.

Check these in order:

1. The marker is on the map, with the right icon and words.
2. The vendor is standing at their spot, in the right clothes.
3. The prompt shows when V walks up.
4. V speaks, the vendor answers, and the shop opens.
5. The stock and money are right. Buy something and sell something.
6. Close the shop. The prompt comes back.

## If something is wrong

| What you see | Where to look |
| --- | --- |
| Nothing at all | Check the ArchiveXL and TweakXL logs for errors. Check that both `.xl` files were installed. |
| A marker but no vendor | Part 3: the community's appearance list is empty, or the entry's character record does not match the `.yaml`. |
| A vendor but no prompt | Part 4, step 7: one of the three community names is wrong. Part 6: the `start` socket does not match the scene's entry point. |
| A vendor but no marker | Part 3: the marker's group is not `AlwaysLoaded`, or its Node Ref does not match `staticNodeRef`. |
| The shop opens empty | Part 1: `vendorType` is missing. |
| The game crashes when V speaks | Part 4: the lipsync sets, performer list or voice tags were removed. |
| The vendor talks with a still mouth | Part 4: the lipmap's hashes or voice tag are wrong. It also happens when the game's voices are not in English. |
| The vendor stands in an odd pose | Part 3: the workspot does not fit the body. Swap `generic__` and `big__`. |
| Stock changes do not show | The stock is stored in the save. Load a save from before V met the vendor, or stay away for longer than the restock time. Opening the shop restarts the clock. |

The game also hides some items on purpose:

| Item | Hidden when |
| --- | --- |
| Health items and grenades | V already has the same or better quality |
| Iconic weapons | V owns it, including in the stash |
| Quickhacks | V already has it |
| Crafting specs | V already knows it |
| Crafting parts, and anything tagged `HideAtVendor` | Always |
| Cyberware | Always, except at a ripperdoc |

A `Gunsmith` does the opposite. At each restock, the game adds weapons that match V's best combat skill.
