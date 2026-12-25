# Native Vendor Kit

Add a working vendor to Cyberpunk 2077 without a vendor framework. You fill in one settings block, run one WolvenKit script, and it writes every file the vendor needs.

The vendor it makes stands where you choose, shows a trade prompt, opens the normal shop screen, buys and sells, restocks, and has a map marker. You choose what V and the vendor say, and what the marker is called.

To build one by hand instead, follow [MANUAL.md](MANUAL.md).

## What you need

- **To make one:** WolvenKit 10 or newer, and Cyber Engine Tweaks to read a position in game.
- **To play with one:** game 2.5 or newer, [ArchiveXL](https://www.nexusmods.com/cyberpunk2077/mods/4198) and [TweakXL](https://www.nexusmods.com/cyberpunk2077/mods/4197). A map marker with its own title or description also needs [redscript](https://www.nexusmods.com/cyberpunk2077/mods/1511).

## Make a vendor

1. **Add the script.** In WolvenKit, open your project, then **Tools > Script Manager**. Make a new script called `make_vendor` and paste in all of `make_vendor.wscript`.

2. **Get the position.** In game, stand where the vendor should stand and face the way they should face. Paste this into the CET console:

   ```lua
   local v = GetPlayer() local p = v:GetWorldPosition() print(string.format("position: { x: %.3f, y: %.3f, z: %.3f, yaw: %.1f },", p.x, p.y, p.z, v:GetWorldYaw()))
   ```

3. **Fill in the settings** at the top of the script. Paste the printed line over `position`. Give `id` a name nobody else will use, starting with your own.

4. **Run the script.** The log ends with `files written`. If it lists errors instead, nothing was written: fix those lines and run it again.

5. **Build > Install**, then load a save and walk up to your vendor.

For a second vendor, change `id` and the rest, then run it again. Each `id` gets its own files, so they never overwrite each other.

## Settings

| Setting | What it does |
| --- | --- |
| `id` | The vendor's internal name. Never change it after release: players would get a new vendor. |
| `name` | The name players see. |
| `position` | Where they stand and which way they face. |
| `entity`, `appearance` | The body, and one look from that body's own list. |
| `faction` | The faction the scanner shows. |
| `workspot` | The animation they play while waiting. |
| `type` | The kind of shop. |
| `prompt` | The words on the button that opens the shop. |
| `playerLine` | What V says, or `null` for silence. |
| `vendorLine` | What the vendor answers, or `null` for silence. |
| `mapMarker` | The map icon, title and description, or `null` for no marker. |
| `money` | Eddies they have to spend on V's items. |
| `buysFromPlayer` | `false` makes a shop that only sells. |
| `restockHours` | In-game hours before the shelf refills. |
| `stock` | What they sell. `count` is exact. `min` and `max` roll a number at each restock. An existing shop's id copies that shop. |

**Picking a look.** These two bodies are the game's own shopkeepers, with dozens of looks each:

- `base\characters\entities\service\service__vendor_wa.ent` (woman)
- `base\characters\entities\service\service__vendor_ma.ent` (man)

To see a body's looks, type any wrong name in `appearance` and run the script. The error lists every one.

**Using a character of your own.** Make them with the wiki's [custom NPC guide](https://wiki.redmodding.org/cyberpunk-2077-modding/modding-guides/npcs/npv-v-as-custom-npc), then put their `.ent` and look in `entity` and `appearance`. The script warns that it cannot check a file outside the base game.

**Picking a faction.** Some to try are `Animals`, `Civilian`, `TheMox`, `TygerClaws` and `Zetatech`. Search for `Factions.` in WolvenKit's **Tweak Browser** to see them all, and leave `Factions.` out of the setting.

**Picking an animation.** Look in `base\workspots\common\ground` in the Asset Browser. `generic__` files fit normal bodies and `big__` files fit big ones. Some to try:

- `generic__stand_ground__stand_around__01`
- `generic__stand_ground_arms_crossed__stand_around__02`
- `big__stand_ground__stand_around__02`

**Finding item ids.** Search for `Items.` in WolvenKit's **Tweak Browser**, or use one of the lists on the wiki's [Equipment Databases](https://wiki.redmodding.org/cyberpunk-2077-modding/for-mod-creators-theory/references-lists-and-overviews/equipment/equipment-databases) page. Items added by a mod work too, but players then need that mod.

**Selling what an existing shop sells.** Put that shop's id in `stock` instead of a list, such as `stock: "Vendors.wbr_hil_clothingshop_01"`. Your vendor then has that shop's items and money, and `money` is not used. The wiki lists every [vendor id](https://wiki.redmodding.org/cyberpunk-2077-modding/for-mod-creators-theory/references-lists-and-overviews/cheat-sheet-tweak-ids/cheat-sheet-vendor-ids).

**Picking the lines.** [LINES.md](LINES.md) has 60 recorded lines ready to copy, and shows how to use any other line in the game. The two lines play one after the other, then the shop opens. With both set to `null`, the shop opens straight away.

**Writing the prompt.** Your own words show the same in every language. To use the game's own translated text, put a game line's id there instead: `"1865109678755434496"` is "What're you selling?".

**Customising the map marker.** `icon` is one of `Autofixer`, `Bar`, `BlackMarket`, `Clothes`, `Food`, `Guns`, `Junk`, `Meds`, `Melee`, `Netrunner` or `Tech`. `title` and `description` are your own words for the map's tooltip. Set both to `null` to keep the game's words, and players will not need redscript. The game's words for `Autofixer` are about buying vehicles, so write your own for that one.

**In the settings, write every `\` in a path twice**, as the examples do.

## If something is wrong

| What you see | Why, and the fix |
| --- | --- |
| No vendor at all | Check that ArchiveXL and TweakXL are installed and that their logs show no errors. |
| Your stock changes do not show | The shelf is stored in the save. Load a save from before you met the vendor, or wait more than `restockHours` without opening the shop. Opening it restarts the clock. |
| One item never shows | See the next table. |
| A gunsmith sells guns you did not list | On a restock, the game adds weapons that match V's best combat skill to any `Gunsmith`. Use another `type` to stop it. |
| The vendor stands in an odd pose | The workspot does not fit the body. Swap `generic__` and `big__`. |

The game hides some items on purpose:

| Item | Hidden when |
| --- | --- |
| Health items and grenades | V already has the same or better quality |
| Iconic weapons | V owns it, including in the stash |
| Quickhacks | V already has it |
| Crafting specs | V already knows it |
| Crafting parts, and anything tagged `HideAtVendor` | Always |
| Cyberware | Always, except at a ripperdoc |

## How it works

A vendor is three things joined together: **a person, a shop and a conversation**. The rest puts them in the world.

| Part | File | Its job |
| --- | --- | --- |
| Person | `r6\tweaks\<id>\<id>.yaml` | The `Character` record. Its `vendorID` is what makes this NPC a shopkeeper. |
| Shop | same file | The `Vendors` record: type, money, restock time and stock. |
| Conversation | `quest\trade.scene` | Shows the prompt, plays the lines and opens the shop screen. |
| Starter | `quest\vendor.questphase` | Starts the scene and switches the map pin on. |
| Place | `sectors\place.streamingsector` | The community that spawns the person, and the spot they stand on. |
| Registry | `sectors\always_loaded.streamingsector` | Tells that community who to spawn. Also holds the pin's marker. |
| Block | `all.streamingblock` | Lists the two sectors, so the game loads them. |
| Map pin | `journal\map_pin.journal` | The icon on the map. |
| Words | `localization\en-us.json` | The vendor's name, and the marker's title and description. |
| Prompt | `localization\subtitles.json`, `trade_lines.json` | Your own prompt text. Not written when the prompt is a game line. |
| Mouth | `localization\en-us.lipmap` | Moves the vendor's mouth. Only written when the vendor speaks. |
| Marker words | `r6\scripts\<id>\<id>.reds` | Puts your title and description on the marker. Only written when you set one. |
| Loader | `archive\pc\mod\<id>.xl` | Tells ArchiveXL about the files above. |

## Going further

**Unlock an item later.** Add `generationPrereqs` to that item in the yaml. The item stays hidden until every condition passes. Vanilla ripperdocs do this with records such as `LootPrereqs.RareCWLevelAvailabilityAtVendor`.

**Dress the stall.** Build the props in World Builder as a separate export. The vendor does not need to be part of it.

Running the script again overwrites its files, including changes you made by hand. It never deletes files. If you turn off the marker, the vendor's line or your own prompt, delete the vendor's folders from the project first.

## Not covered

- **Ripperdocs.** Their cyberware screen and chair need more than this kit writes.
- **Vending machines and drop points.** They are devices, not people, and work differently.
- **A vendor who appears or leaves during a quest.** The script's vendor is always there.
- **A new voice.** The lines come from the game's own recordings.
- **A new icon picture.** The marker uses the game's own shop icons.

## Example

`example` holds the vendor from the settings the script comes with, ready to install as a mod. She sells fruit from behind the front counter of the Juice Bar in West Wind Estate, Pacifica, facing the street. The bar is part of the [Juice](https://www.nexusmods.com/cyberpunk2077/mods/34245) mod, so install that too. Her marker has its own words, so the example also needs redscript.

## License

Licensed under the [MIT License](LICENSE). Use, change and share this kit, including in your own mods. Keep the licence notice with any copy. The vendors you make with it are yours, and need no notice.

Not affiliated with or endorsed by CD PROJEKT RED.

This project was developed with the assistance of an LLM. All in-game testing and code validation was performed by a human. No rogue AIs were permitted through the Blackwall.
