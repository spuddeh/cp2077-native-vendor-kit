# Making a vendor by hand

This guide builds a complete vendor without a vendor framework. They stand where you choose, show a trade prompt and open the game's own shop screen. They buy, sell, restock and have a map marker.

It uses the same method the base game uses for its own shops. The example is a woman selling fruit, with the id `yourname_fruit_stand`.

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
| Community | `$/mod/#yourname_fruit_stand_community` |
| Entry in the community | `vendor` |
| Spot they stand on | `$/mod/#yourname_fruit_stand_spot` |
| Map marker position | `$/mod/#yourname_fruit_stand_pin` |

Never change the id after release. Players would get a new vendor with new stock.

### Making a file from JSON

Parts 2, 4, 5 and 6 give a file as JSON. To turn one into a game file:

1. In WolvenKit's Project Explorer, open the **raw** folder. Make the folder named in that part.
2. Save the JSON there, with the name given and `.json` added to the end. `map_pin.journal` is saved as `map_pin.journal.json`, and `en-us.json` as `en-us.json.json`.
3. Replace every `yourname_fruit_stand` with your own id. In JSON, a path has every `\` written twice.
4. Right-click the file and choose **Convert from JSON**. The game file appears in the **archive** folder.

## 1. The person and the shop

In your project's **resources** folder, make `r6\tweaks\yourname_fruit_stand\yourname_fruit_stand.yaml`:

```yaml
# Who the vendor is. The base is a vanilla shopkeeper: friendly, and never flees or fights.
Character.yourname_fruit_stand:
  $base: Character.wat_kab_junkshop_01
  entityTemplatePath: base\characters\entities\service\service__vendor_wa.ent
  appearanceName: vendors_wa_vendor_wa_01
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
- `appearanceName` is one look from that body. Open the `.ent` in WolvenKit and read the names in its `appearances` list.
- `vendorID` is what makes this person a shopkeeper.

**The shop**

| Field | What to put |
| --- | --- |
| `vendorType` | `Armorsmith`, `Clothing`, `Food`, `Gunsmith`, `Junk`, `Kiosk`, `Market`, `Medical` or `TechJunk`, after `VendorType.`. **Without it, the shop opens empty.** |
| `inGameTimeToRestock` | Seconds of game time. `86400` is one day. |
| `Items.money` | The eddies the vendor has to spend. |
| `itemStock` | One block per item. `gamedataConstantStatModifier_Record` with `value` is an exact number. `gamedataRandomStatModifier_Record` with `min` and `max` rolls a new number at each restock. |

For a shop that sells but never buys, add this line to the shop:

```yaml
  customerInverseFilterTags: [NoSell]
```

Taking away the vendor's money is not enough, because they can spend what V has just paid them.

To hide an item until V has earned it, add `generationPrereqs` to its block, with a list of prereq records. `availabilityPrereq` shows the item but stops V buying it.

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

This part is done in game with World Builder. The wiki explains [AI spots](https://wiki.redmodding.org/cyberpunk-2077-modding/modding-guides/world-editing/ai-and-npcs/placing-aispot-nodes.md), [communities](https://wiki.redmodding.org/cyberpunk-2077-modding/modding-guides/world-editing/ai-and-npcs/creating-communities.md) and [exporting](https://wiki.redmodding.org/cyberpunk-2077-modding/modding-guides/world-editing/object-spawner/exporting-from-object-spawner.md) in more detail.

You need two groups, because the map marker must stay loaded wherever V is.

**Group 1: the vendor**

Install the mod with part 1 done before you start the game. World Builder can then show your own vendor on the spot. Their name will not show until part 8.

1. Spawn an **AI > AI Spot** where the vendor should stand. Pick a workspot from `base\workspots\common\ground`: `generic__` files fit normal bodies, and `big__` files fit big ones. `generic__stand_ground__stand_around__01` is a good start.
2. Turn the spot to face the customer, and leave **Is Infinite** ticked. Set its **Node Ref** to `$/mod/#yourname_fruit_stand_spot`.
3. Open the spot's **Previewing Options**. Set **NPC Record** to `Character.yourname_fruit_stand`, then set **NPC Appearance** to the look you used in the `.yaml`. Set the record first, because changing it resets the appearance.
4. Spawn an **AI > Community** in the same place. Leave **Area Type** on **Streamable**. Set **CommunityID (NodeRef)** to `$/mod/#yourname_fruit_stand_community`.
5. Select the AI Spot and the community in the **Spawned** tab and press **Ctrl+G** to put them in one group. Then select only the AI Spot and press **Add To Community**. If the list of communities is empty, the two are not in the same group. Choose your community, then `+ [Entry]`, `+ [Phase]` and `+ [Period]`. Leave **Marking** empty and **Link Type** on **NodeRef**, then press **Add To Community**.
6. Select the community and rename what the button made: the entry from `entry_1` to `vendor`, and the phase from `phase_1` to `default`. Then check the rest:

   | Field | Value |
   | --- | --- |
   | Character record | `Character.yourname_fruit_stand` |
   | Active On Start | Ticked |
   | Appearances | Your look from the `.yaml`. **With an empty list, nobody spawns.** |
   | Hour | `Day`. With only one period, the vendor is there day and night. |
   | Quantity | `1` |
   | Spot | `$/mod/#yourname_fruit_stand_spot` |

**Group 2: the map marker**

7. Spawn a **Meta > Static Marker** in the same place. Set its **Node Ref** to `$/mod/#yourname_fruit_stand_pin`. Select it alone and press **Ctrl+G** to give it a group of its own.

**Export**

8. Save both groups and add them to the **Export** tab. Set **Project Name** to your id.
9. Set **Sector Category** to **AlwaysLoaded** for the marker group. Use **Interior** or **Exterior** for the vendor group.
10. Press **Full export**. In WolvenKit, choose **File > Import > Import WorldBuilder .json** and pick the exported file.

The import adds the sectors, `yourname_fruit_stand\all.streamingblock` and `yourname_fruit_stand.xl`. One extra sector, ending in `_always_loaded`, holds the list of who the community spawns. Keep it.

Remove or hide the World Builder groups in game before testing, or you will see two of everything.

## 4. The conversation

The quickest way to a working scene is to cut down a vanilla one. This uses the Kabuki junk shop, which already shows a prompt, plays V's line and opens a shop.

### Copy the scene

1. In the Asset Browser, find `base\open_world\vendors\watson\kabuki\wat_kab_junkshop_01\wat_kab_junkshop_01.scene` and add it to your project.
2. Move it to `yourname_fruit_stand\quest\trade.scene`. Check that no copy is left at the old path, or your mod will change the vanilla shop too.

### Cut the graph down

3. Open the scene's graph. Keep these four nodes and delete the rest with right-click > **Destroy Node**:

   | Node | Type | What it does |
   | --- | --- | --- |
   | 4 | `scnStartNode` | Start |
   | 5 | `scnChoiceNode` | Shows the prompt |
   | 6 | `scnSectionNode` | Plays the lines |
   | 8 | `scnQuestNode` | Opens the shop screen |

4. Connect them in a loop: **4 > 5 > 6 > 8 > 5**. Leave from the first output of node 5, and enter node 8 through **In**, not `CutDestination`. The way back from 8 to 5 is what lets V trade again.
5. In node 5, delete the second entry in `options`. It is the "Who are you?" question.
6. In node 6, open `events`. Delete everything except the two `scnDialogLineEvent` entries whose `screenplayLineId` is `1` (V) and `257` (the vendor).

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
12. In `notablePoints`, delete the entry for node 100.
13. In `screenplayStore`, keep only lines `1` and `257`, and option `2`.

**Keep `lipsyncAnimSets`, `performersDebugSymbols` and every `voicetagId`.** Without them, the game crashes when V speaks.

### Choose what V says

Any line V has recorded will work. [LINES.md](LINES.md) lists 60 shop lines with their ids and scenes, and the [journal archive](https://spuddeh.github.io/cp2077-journal-archive/) can search the rest.

Open the scene the line comes from and read two things:

- In `screenplayStore` > `lines`, find the entry whose `locstringId` is the line's id. Note its `itemId` and its two lipsync animation names.
- In the scene's section nodes, find the `scnDialogLineEvent` whose `screenplayLineId` is that `itemId`. Note its `duration`. A line with a duration of `0` is never played there, so pick another.

Then set these in your scene:

| Where | Field | Value |
| --- | --- | --- |
| `screenplayStore` > `lines`, item `1` | `locstringId` | The line's id |
| | `femaleLipsyncAnimationName`, `maleLipsyncAnimationName` | The two names |
| Node 6, event for line `1` | `startTime` | `0` |
| | `duration` | The duration |

### Choose what the vendor answers

Set line `257` and its event the same way, with one difference: `startTime` is V's duration plus `200`, which leaves a short pause.

The vendor also needs the right voice. In the scene the line comes from, find the speaker in `actors`. Copy their `voicetagId` to `actors` > 0 > `voicetagId` in yours.

Next, make their mouth move:

1. Open **Tools > Hash Tool** and paste in the path of the scene the line comes from. Copy the depot path hash.
2. Add `base\localization\en-us.lipmap` to your project, open it, and find that hash in `scenePaths`. Note its position in the list.
3. Go to the same position in `sceneEntries`. Find the vendor's voice tag in `actorVoiceTags`, then copy the `.anims` path at the same position in `animSets`.
4. **Delete that lipmap from your project.** Leaving it in would replace the game's own.
5. In your scene, paste the `.anims` path into `resouresReferences` > `lipsyncAnimSets` > 0 > `asyncRefLipsyncAnimSet`.
6. Make `yourname_fruit_stand\localization\en-us.lipmap` from this JSON:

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
| `actorVoiceTags` | The vendor's voice tag |
| `animSets` | The `.anims` path from step 3 |
| `scenePaths` | The hash of **your** scene's path, `yourname_fruit_stand\quest\trade.scene` |
| `scenePreviewPaths` | The hash of the same path ending in `.scenepreview` |

### Set the length

In node 6, set `sectionDuration` > `stu` to the last line's `startTime` plus its `duration`, plus `200`. The shop opens when that time is up. All times are in thousandths of a second.

**For a vendor who does not answer,** delete line `257` and its event, and skip the lipmap. **For nobody speaking,** delete node 6 as well and connect node 5 straight to node 8.

### Choose the prompt

The prompt is `screenplayStore` > `options` > 0 > `locstringId`. It is already set to `1865109678755434496`, "What're you selling?". The id of any other spoken line works too, and the game's own lines are already translated.

To write your own words, make up a random 18-digit number. This is your prompt's id. The example uses `440015064513747210`.

1. Set `locstringId` to your id.
2. In `locStore` > `vpEntries`, add an entry. Set `content` to your words, and `variantId` to another made-up number. Note the entry's position in the list, counting from 0.
3. In `locStore` > `vdEntries`, add an entry with these values:

   | Field | Value |
   | --- | --- |
   | `localeId` | `en_us` |
   | `locstringId` | Your prompt's id |
   | `signature` > `val` | `3` |
   | `variantId` | The same number as in step 2 |
   | `vpeIndex` | The position from step 2 |

4. Make `yourname_fruit_stand\localization\trade_lines.json`, which holds the words:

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
| Junk | `ServicePointJunkVariant` | Both |
| Tech | `ServicePointTechVariant` | Both |
| Black market | `Zzz14_ServicePointBlackMarketVariant` | Both |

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

Choose **Build > Install** in WolvenKit, start the game and load a save. Check these in order:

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
