# Native Vendor Kit

Add a working vendor to Cyberpunk 2077 without a vendor framework. You fill in one settings block, run one WolvenKit script, and it writes every file the vendor needs.

The vendor it makes stands where you choose, shows a trade prompt, opens the normal shop screen, buys and sells, restocks, and has a map pin.

## What you need

- **To make one:** WolvenKit 10 or newer, and Cyber Engine Tweaks to read a position in game.
- **To play with one:** game 2.5 or newer, [ArchiveXL](https://www.nexusmods.com/cyberpunk2077/mods/4198) and [TweakXL](https://www.nexusmods.com/cyberpunk2077/mods/4197).

## Make a vendor

1. **Add the script.** In WolvenKit, open your project, then **Tools > Script Manager**. Make a new script called `make_vendor` and paste in all of `make_vendor.wscript`.

2. **Get the position.** In game, stand where the vendor should stand and face the way they should face. Paste this into the CET console:

   ```lua
   local v = GetPlayer() local p = v:GetWorldPosition() print(string.format("position: { x: %.3f, y: %.3f, z: %.3f, yaw: %.1f },", p.x, p.y, p.z, v:GetWorldYaw()))
   ```

3. **Fill in the settings** at the top of the script. Paste the printed line over `position`. Give `id` a name nobody else will use, starting with your own.

4. **Run the script.** The log ends with `9 files written`. If it lists errors instead, nothing was written: fix those lines and run it again.

5. **Build > Install**, then load a save and walk up to your vendor.

For a second vendor, change `id` and the rest, then run it again. Each `id` gets its own files, so they never overwrite each other.

## Settings

| Setting | What it does |
| --- | --- |
| `id` | The vendor's internal name. Never change it after release: players would get a new vendor. |
| `name` | The name players see. |
| `position` | Where they stand and which way they face. |
| `entity`, `appearance` | The body, and one look from that body's own list. |
| `workspot` | The animation they play while waiting. |
| `type` | The kind of shop. |
| `mapIcon` | The map icon, or `null` for no pin. |
| `money` | Eddies they have to spend on V's items. |
| `buysFromPlayer` | `false` makes a shop that only sells. |
| `restockHours` | In-game hours before the shelf refills. |
| `stock` | What they sell. `count` is exact. `min` and `max` roll a number at each restock. |

**Picking a look.** These two bodies are the game's own shopkeepers, with dozens of looks each:

- `base\characters\entities\service\service__vendor_wa.ent` (woman)
- `base\characters\entities\service\service__vendor_ma.ent` (man)

To see a body's looks, type any wrong name in `appearance` and run the script. The error lists every one.

**Picking an animation.** Look in `base\workspots\common\ground` in the Asset Browser. `generic__` files fit normal bodies and `big__` files fit big ones. Some to try:

- `generic__stand_ground__stand_around__01`
- `generic__stand_ground_arms_crossed__stand_around__02`
- `big__stand_ground__stand_around__02`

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
| Conversation | `quest\trade.scene` | Shows the prompt, plays V's line and opens the shop screen. |
| Starter | `quest\vendor.questphase` | Starts the scene and switches the map pin on. |
| Place | `sectors\place.streamingsector` | The community that spawns the person, and the spot they stand on. |
| Registry | `sectors\always_loaded.streamingsector` | Tells that community who to spawn. Also holds the pin's marker. |
| Block | `all.streamingblock` | Lists the two sectors, so the game loads them. |
| Map pin | `journal\map_pin.journal` | The icon on the map. |
| Name | `localization\en-us.json` | The name players see. |
| Loader | `archive\pc\mod\<id>.xl` | Tells ArchiveXL about the files above. |

### If you build or edit one by hand

These break a vendor with no error message:

- **A `Vendors` record needs a `vendorType`.** Without one the shop opens empty.
- **The community's appearance list needs a look in it.** With an empty list nobody spawns, even if the `Character` record names one.
- **The community and its entry must match everywhere.** The scene names them in three places (the actor, the performer list and the shop panel) and the journal names them once.
- **Do not strip the scene's lipsync sets, performer list or voice tags.** The game crashes when V speaks.
- **`NoSell` is what stops a shop buying.** Removing the vendor's money does not: they spend what V just paid them.

## Going further

**Unlock an item later.** Add `generationPrereqs` to that item in the yaml. The item stays hidden until every condition passes. Vanilla ripperdocs do this with records such as `LootPrereqs.RareCWLevelAvailabilityAtVendor`.

**Change the prompt or V's line.** Both are line ids in `trade.scene`, under `screenplayStore`. The prompt is `1865109678755434496` ("What're you selling?") and V's line is `1865109678788988928`.

**Dress the stall.** Build the props in World Builder as a separate export. The vendor does not need to be part of it.

Running the script again overwrites its files, including changes you made by hand.

## Not covered

- **Ripperdocs.** Their cyberware screen and chair need more than this kit writes.
- **Vending machines and drop points.** They are devices, not people, and work differently.
- **A vendor who appears or leaves during a quest.** The script's vendor is always there.
- **A vendor who speaks.** V says a line and the vendor does not answer.

## Example

`example` holds the vendor from the settings the script comes with, ready to install as a mod. She sells fruit from behind the front counter of the Juice Bar in West Wind Estate, Pacifica, facing the street. The bar is part of the [Juice](https://www.nexusmods.com/cyberpunk2077/mods/34245) mod, so install that too.
