// Native Vendor Kit: writes a complete vendor into the open WolvenKit project.
// Requires WolvenKit 10 or newer (game 2.5 or newer). README.md is the guide.
// @version 0.3.0

//////////////// Your vendor //////////////////

const VENDOR = {
	// Unique to this vendor across every mod: start it with your own name. Lower case, no spaces.
	// Changing it after release makes a new vendor, with fresh stock, in every player's save.
	id: "yourname_fruit_stand",

	// The name players see.
	name: "Fruit Stand",

	// Where the vendor stands and which way they face. README step 2 prints this line for you.
	position: { x: -2514.801, y: -2348.777, z: 8.960, yaw: 30.0 },

	// The body, and one look from that body's own list of appearances.
	entity: "base\\characters\\entities\\service\\service__vendor_wa.ent",
	appearance: "vendors_wa_vendor_wa_01",

	// The faction the scanner shows, such as Civilian, Animals, TheMox or Zetatech.
	faction: "Civilian",

	// What the vendor does while waiting. "generic__" fits normal bodies, "big__" fits big ones.
	workspot: "base\\workspots\\common\\ground\\generic__stand_ground__stand_around__01.workspot",

	// Armorsmith, Clothing, Food, Gunsmith, Junk, Kiosk, Market, Medical or TechJunk
	type: "Food",

	// The words on the button that starts a trade. Write your own, or give a game line's id
	// to use the game's text, which is already translated.
	prompt: "What fruit do you have?",

	// What V says, then what the vendor answers. Both are lines the game already recorded:
	// copy them from LINES.md. null for silence.
	playerLine: { id: "1864894420329713668", scene: "base\\open_world\\vendors\\watson\\kabuki\\wat_kab_foodshop_01\\wat_kab_foodshop_01.scene" },
	vendorLine: { id: "1979357078392983552", scene: "base\\open_world\\vendors\\watson\\northside\\wat_nid_foodshop_02\\wat_nid_foodshop_02.scene" },

	// The map marker. null for no marker.
	// icon: Autofixer, Bar, BlackMarket, Clothes, Food, Guns, Junk, Meds, Melee, Netrunner or Tech.
	// title and description: your own words, or null to keep the game's words for that icon.
	mapMarker: {
		icon: "Food",
		title: "Juice Bar Fruit Stand",
		description: "Fresh fruit, sold at the front counter.",
	},

	// Eddies the vendor has to spend, and whether they buy from V at all.
	money: 5000,
	buysFromPlayer: true,

	// In-game hours before the shelf refills, counted from the last time V opened the shop.
	restockHours: 24,

	// The shelf. count is exact; min and max roll a new number at each restock.
	// Or one existing shop's id, such as stock: "Vendors.wbr_hil_clothingshop_01", to sell what
	// that shop sells. The money is then that shop's too, and the money setting is not used.
	stock: [
		{ item: "Items.GoodQualityFood1", count: 10 },
		{ item: "Items.GoodQualityDrink3", count: 5 },
		{ item: "Items.LowQualityFood21", min: 3, max: 8 },
	],
}

///////////////////////////////////////////////

import * as Logger from 'Logger.wscript';

const TYPES = ["Armorsmith", "Clothing", "Food", "Gunsmith", "Junk", "Kiosk", "Market", "Medical", "TechJunk"]
const ICONS = {
	Autofixer: "Zzz01_CarForPurchaseVariant",
	Bar: "ServicePointBarVariant",
	BlackMarket: "Zzz14_ServicePointBlackMarketVariant",
	Clothes: "ServicePointClothesVariant",
	Food: "ServicePointFoodVariant",
	Guns: "ServicePointGunsVariant",
	Junk: "ServicePointJunkVariant",
	Meds: "ServicePointMedsVariant",
	Melee: "ServicePointMeleeTrainerVariant",
	Netrunner: "ServicePointNetTrainerVariant",
	Tech: "ServicePointTechVariant",
}

// Ids inside the trade scene template.
const VENDOR_ACTOR = 0
const PLAYER_ACTOR = 1
const SHOP_NODE = 8
const LINE_GAP = 200
const ENTRY = "vendor"
const PHASE = "default"
const START = "start"
// World Builder's default ranges, in metres.
const NODE_RANGE = { primary: 100, secondary: 85 }
const COMMUNITY_RANGE = { primary: 200, secondary: 170 }
const SECTOR_EXTENT = { x: 150, y: 150, z: 100 }
const LOGIC_FLAGS = "FLAG_AllowForceStreamIn, FLAG_Building"
const SPOT_FLAGS = LOGIC_FLAGS + ", FLAG_Culling_IsCullable, FLAG_Culling_IsForceCulledNearPeripheral, FLAG_FallbackDrop"

// CR2W JSON helpers

const cname = (value) => ({ $type: "CName", $storage: "string", $value: value })
const nodeRef = (value) => ({ $type: "NodeRef", $storage: "string", $value: value })
const tdbid = (value) => ({ $type: "TweakDBID", $storage: "string", $value: value })
const resource = (path) => ({ DepotPath: { $type: "ResourcePath", $storage: "string", $value: path }, Flags: "Soft" })
const vector = (type, p) => ({ $type: type, X: p.x, Y: p.y, Z: p.z })

// A handle is one object that several places can point at.
class Handle {
	constructor(data) { this.data = data }
}
const handle = (data) => new Handle(data)

// Numbers every handle: the first use holds the data, later uses refer back to it.
const resolveHandles = (root) => {
	const ids = new Map()
	const walk = (value) => {
		if (value instanceof Handle) {
			if (ids.has(value)) {
				return { HandleRefId: ids.get(value) }
			}
			const id = ids.size.toString()
			ids.set(value, id)
			return { HandleId: id, Data: walk(value.data) }
		}
		if (Array.isArray(value)) {
			return value.map(walk)
		}
		if (value !== null && typeof value === "object") {
			return Object.fromEntries(Object.entries(value).map(([key, item]) => [key, walk(item)]))
		}
		return value
	}
	return walk(root)
}

const toFile = (rootChunk) => wkit.JsonToCR2W(JSON.stringify({
	Header: { WolvenKitVersion: "10.0.0", WKitJsonVersion: "0.0.9", GameVersion: 2500, DataType: "CR2W" },
	Data: { Version: 195, BuildVersion: 0, RootChunk: resolveHandles(rootChunk), EmbeddedFiles: [] },
}))

const fnv1a64 = (text) => {
	let hash = 0xcbf29ce484222325n
	for (const char of text) {
		hash = BigInt.asUintN(64, (hash ^ BigInt(char.charCodeAt(0))) * 0x100000001b3n)
	}
	return hash.toString()
}

// An id for something this script makes up, kept inside the range the game's own ids use.
const newId = (text) => BigInt.asUintN(62, BigInt(fnv1a64(text))).toString()

// A node's id in the world is the hash of its NodeRef without the # signs.
const hashNodeRef = (ref) => fnv1a64(ref.replace(/#/g, ""))

const rotation = (yaw) => {
	const half = yaw * Math.PI / 360
	return { $type: "Quaternion", i: 0, j: 0, k: Math.sin(half), r: Math.cos(half) }
}

// World files

const nodeInstance = (index, node) => ({
	$type: "worldCompiledNodeInstanceSetupInfo",
	dataGroup: "Base",
	globalNodeId: { $type: "worldGlobalNodeID", hash: hashNodeRef(node.ref) },
	instanceIndex: 4294967295,
	nodeFlags: node.flags,
	nodeIdx: index.toString(),
	preboostStreamingRefPoint: vector("Vector3", node.position),
	scale: { $type: "Vector3", X: 1, Y: 1, Z: 1 },
	secondaryRefPointDistance: node.secondary,
	secondaryRefPointPosition: vector("Vector3", node.position),
	streamingDistance: node.primary,
	streamingPriority: "1",
	streamingRefPoint: vector("Vector3", node.position),
	transform: {
		$type: "Transform",
		orientation: node.orientation,
		position: { ...vector("Vector4", node.position), W: 0 },
	},
})

const sectorFile = (category, nodes) => toFile({
	$type: "worldStreamingSector",
	category: category,
	cookingPlatform: "PLATFORM_PC",
	level: 1,
	nodeData: {
		BufferId: "0",
		Flags: 0,
		Type: "WolvenKit.RED4.Archive.Buffer.worldNodeDataBuffer, WolvenKit.RED4, Version=10.0.0.0, Culture=neutral, PublicKeyToken=null",
		Data: nodes.map((node, index) => nodeInstance(index, node)),
	},
	nodeRefs: nodes.filter((node) => node.named).map((node) => nodeRef(node.ref)),
	nodes: nodes.map((node) => handle({ ...node.data, isVisibleInGame: 1 })),
	variantIndices: [0],
	version: 68,
})

// The vendor's place: the community that spawns them and the spot they stand on.
const placeSector = (v) => {
	const common = { position: v.position, orientation: rotation(v.position.yaw), named: true }
	return sectorFile("Exterior", [
		{
			...common, ...COMMUNITY_RANGE, ref: v.refs.community, flags: "FLAG_AllowForceStreamIn",
			data: {
				$type: "worldCompiledCommunityAreaNode_Streamable",
				debugName: cname(v.id + " community"),
				sourceObjectId: { $type: "entEntityID", hash: hashNodeRef(v.refs.community) },
				streamingDistance: COMMUNITY_RANGE.primary,
				area: handle({
					$type: "communityArea",
					entriesData: [{
						$type: "communityCommunityEntrySpotsData",
						entryName: cname(ENTRY),
						phasesData: [{
							$type: "communityCommunityEntryPhaseSpotsData",
							entryPhaseName: cname(PHASE),
							timePeriodsData: [{
								$type: "communityCommunityEntryPhaseTimePeriodData",
								isSequence: 0,
								periodName: cname("Day"),
								spotNodeIds: [{ $type: "worldGlobalNodeID", hash: hashNodeRef(v.refs.spot) }],
							}],
						}],
					}],
				}),
			},
		},
		{
			...common, ...NODE_RANGE, ref: v.refs.spot, flags: SPOT_FLAGS,
			data: {
				$type: "worldAISpotNode",
				debugName: cname(v.id + " spot"),
				isWorkspotInfinite: 1,
				useCrowdBlacklist: 1,
				useCrowdWhitelist: 1,
				spot: handle({
					$type: "AIActionSpot",
					ActorBodytypeE3: "Undefined",
					clippingSpaceOrientation: 180,
					clippingSpaceRange: 120,
					resource: resource(v.workspot),
				}),
			},
		},
	])
}

// The always-loaded half: who the community spawns, and the map pin's marker.
const registrySector = (v) => {
	const fixedPoint = (value) => ({ $type: "FixedPoint", Bits: Math.round(value * 131072) })
	const origin = { x: 0, y: 0, z: 0 }
	const nodes = [{
		ref: v.refs.registry, named: false, flags: "FLAG_AllowForceStreamIn",
		position: origin, orientation: rotation(0), primary: 99999999, secondary: 17.320507,
		data: {
			$type: "worldCommunityRegistryNode",
			debugName: cname(v.id + " registry"),
			communitiesData: [{
				$type: "worldCommunityRegistryItem",
				communityAreaType: "Streamable",
				communityId: { $type: "gameCommunityID", entityId: { $type: "entEntityID", hash: hashNodeRef(v.refs.community) } },
				entriesInitialState: [{
					$type: "worldCommunityEntryInitialState",
					entryActiveOnStart: 1,
					entryName: cname(ENTRY),
					initialPhaseName: cname(PHASE),
				}],
				template: handle({
					$type: "communityCommunityTemplateData",
					entries: [handle({
						$type: "communitySpawnEntry",
						characterRecordId: tdbid(v.records.character),
						entryName: cname(ENTRY),
						spawnInView: "default__true_",
						phases: [handle({
							$type: "communitySpawnPhase",
							alwaysSpawned: "default__false_",
							appearances: [cname(v.appearance)],
							phaseName: cname(PHASE),
							timePeriods: [{
								$type: "communityPhaseTimePeriod",
								hour: "Day",
								quantity: 1,
								spotNodeRefs: [nodeRef(v.refs.spot)],
							}],
						})],
					})],
				}),
			}],
			workspotsPersistentData: [{
				$type: "AISpotPersistentData",
				globalNodeId: { $type: "worldGlobalNodeID", hash: hashNodeRef(v.refs.spot) },
				isEnabled: 1,
				worldPosition: {
					$type: "WorldPosition",
					x: fixedPoint(v.position.x),
					y: fixedPoint(v.position.y),
					z: fixedPoint(v.position.z),
				},
				yaw: v.position.yaw,
			}],
		},
	}]
	if (v.mapMarker) {
		nodes.push({
			ref: v.refs.pin, named: true, flags: LOGIC_FLAGS,
			position: v.position, orientation: rotation(v.position.yaw), ...NODE_RANGE,
			data: { $type: "worldStaticMarkerNode", debugName: cname(v.id + " pin"), isEnabled: 1 },
		})
	}
	return sectorFile("AlwaysLoaded", nodes)
}

const blockFile = (v) => {
	const descriptor = (category, path, min, max) => ({
		$type: "worldStreamingSectorDescriptor",
		blockIndex: { $type: "worldStreamingBlockIndex", rldGridCell: 0 },
		category: category,
		data: resource(path),
		level: 1,
		numNodeRanges: 1,
		streamingBox: {
			$type: "Box",
			Max: { ...vector("Vector4", max), W: -3.40282347e+38 },
			Min: { ...vector("Vector4", min), W: 3.40282347e+38 },
		},
	})
	const shift = (sign) => ({
		x: v.position.x + sign * SECTOR_EXTENT.x,
		y: v.position.y + sign * SECTOR_EXTENT.y,
		z: v.position.z + sign * SECTOR_EXTENT.z,
	})
	const far = 99999
	return toFile({
		$type: "worldStreamingBlock",
		descriptors: [
			descriptor("Exterior", v.files.place, shift(-1), shift(1)),
			descriptor("AlwaysLoaded", v.files.registry, { x: -far, y: -far, z: -far }, { x: far, y: far, z: far }),
		],
	})
}

// Quest files

const sceneFile = (v) => {
	const scene = JSON.parse(SCENE
		.replaceAll("%COMMUNITY%", v.refs.community)
		.replaceAll("%ENTRY%", ENTRY)
		.replaceAll("%VENDOR%", v.records.vendor)
		.replaceAll("%START%", START), (key, value) => {
		// The template's own handles become Handle objects, so they are numbered with the rest.
		return value !== null && typeof value === "object" && "HandleId" in value ? handle(value.Data) : value
	})
	const locstring = (id) => ({ $type: "scnlocLocstringId", ruid: id })

	scene.screenplayStore.options[0].locstringId = locstring(v.promptId)
	if (v.ownPrompt) {
		scene.locStore.vdEntries.push({
			$type: "scnlocLocStoreEmbeddedVariantDescriptorEntry",
			localeId: "en_us",
			locstringId: locstring(v.promptId),
			signature: { $type: "scnlocSignature", val: "3" },
			variantId: { $type: "scnlocVariantId", ruid: newId(v.id + "_prompt_variant") },
			vpeIndex: scene.locStore.vpEntries.length,
		})
		scene.locStore.vpEntries.push({
			$type: "scnlocLocStoreEmbeddedVariantPayloadEntry",
			content: v.prompt,
			variantId: { $type: "scnlocVariantId", ruid: newId(v.id + "_prompt_variant") },
		})
	}

	// V speaks first, then the vendor, then the shop opens.
	const spoken = [
		{ line: v.voices.player, speaker: PLAYER_ACTOR, addressee: VENDOR_ACTOR, item: 1 },
		{ line: v.voices.vendor, speaker: VENDOR_ACTOR, addressee: PLAYER_ACTOR, item: 257 },
	].filter((entry) => entry.line)
	const graph = scene.sceneGraph.data
	const choice = graph.graph.find((node) => node.data.$type === "scnChoiceNode").data
	const talk = graph.graph.find((node) => node.data.$type === "scnSectionNode").data
	let time = 0
	talk.events = spoken.map((entry) => {
		const event = handle({
			$type: "scnDialogLineEvent",
			additionalSpeakers: { $type: "scnAdditionalSpeakers", role: "Full" },
			duration: entry.line.duration,
			id: { $type: "scnSceneEventId", id: newId(v.id + "_line_" + entry.item) },
			screenplayLineId: { $type: "scnscreenplayItemId", id: entry.item },
			startTime: time,
			visualStyle: "regular",
			voParams: { $type: "scnDialogLineVoParams", voContext: "Vo_Context_Quest", voExpression: "Vo_Expression_Spoken" },
		})
		time += entry.line.duration + LINE_GAP
		return event
	})
	talk.sectionDuration.stu = time
	scene.screenplayStore.lines = spoken.map((entry) => ({
		$type: "scnscreenplayDialogLine",
		addressee: { $type: "scnActorId", id: entry.addressee },
		femaleLipsyncAnimationName: cname(entry.line.femaleAnimation),
		itemId: { $type: "scnscreenplayItemId", id: entry.item },
		locstringId: locstring(entry.line.id),
		maleLipsyncAnimationName: cname(entry.line.maleAnimation),
		speaker: { $type: "scnActorId", id: entry.speaker },
		usage: { $type: "scnscreenplayLineUsage", playerGenderMask: { $type: "scnGenderMask", mask: 3 } },
	}))
	if (spoken.length === 0) {
		// Nobody speaks: the button opens the shop directly.
		choice.outputSockets[0].destinations = [{
			$type: "scnInputSocketId",
			isockStamp: { $type: "scnInputSocketStamp", name: 0, ordinal: 1 },
			nodeId: { $type: "scnNodeId", id: SHOP_NODE },
		}]
		graph.graph = graph.graph.filter((node) => node.data !== talk)
	}
	if (v.voices.vendor) {
		const actor = scene.actors[0]
		actor.voicetagId.id = v.voices.vendor.voicetag
		scene.resouresReferences.lipsyncAnimSets[actor.lipsyncAnimSet.id].asyncRefLipsyncAnimSet = resource(v.voices.vendor.lipsync)
	}
	return toFile(scene)
}

// When the game loads: start the trade scene and switch the map pin on.
const phaseFile = (v) => {
	const socket = (name, type) => handle({ $type: "questSocketDefinition", connections: [], name: cname(name), type: type })
	const connect = (from, to) => {
		const wire = handle({ $type: "graphGraphConnectionDefinition", destination: to, source: from })
		from.data.connections.push(wire)
		to.data.connections.push(wire)
	}
	const cut = () => socket("CutDestination", "CutDestination")

	const begin = socket("Out", "Output")
	const sceneStart = socket(START, "Input")
	connect(begin, sceneStart)

	const nodes = [
		handle({ $type: "questInputNodeDefinition", id: 1, socketName: cname("In1"), sockets: [cut(), begin] }),
		handle({
			$type: "questSceneNodeDefinition",
			id: 2,
			interruptionOperations: [handle({ $type: "scnToggleInterruption_InterruptionOperation", enable: 1 })],
			sceneFile: resource(v.files.scene),
			sceneLocation: { $type: "scnWorldMarker", nodeRef: nodeRef(v.refs.spot), type: "NodeRef" },
			sockets: [cut(), sceneStart],
		}),
	]
	if (v.mapMarker) {
		const active = socket("Active", "Input")
		connect(begin, active)
		nodes.push(handle({
			$type: "questJournalNodeDefinition",
			id: 3,
			sockets: [cut(), active, socket("Failed", "Input"), socket("Inactive", "Input"), socket("Succeeded", "Input"), socket("Out", "Output")],
			type: handle({
				$type: "questJournalEntry_NodeType",
				path: handle({
					$type: "gameJournalPath",
					className: cname("gameJournalPointOfInterestMappin"),
					editorPath: "",
					fileEntryIndex: -1,
					realPath: "points_of_interest/service_points/" + v.id,
				}),
				sendNotification: 0,
			}),
		}))
	}
	return toFile({ $type: "questQuestPhaseResource", graph: handle({ $type: "questGraphDefinition", nodes: nodes }) })
}

const journalFile = (v) => {
	const pin = handle({
		$type: "gameJournalPointOfInterestMappin",
		id: v.id,
		dynamicEntityRef: { $type: "gameEntityReference", names: [cname(ENTRY)], reference: nodeRef(v.refs.community), type: "EntityRef" },
		mappinData: {
			$type: "gamemappinsPointOfInterestMappinData",
			active: 1,
			dynamicMappinDef: tdbid("Mappins.DynamicPointOfInterestMappinDefinition"),
			dynamicMappinRadius: 30,
			slotName: cname("UI_Interaction"),
			slotOffset: { $type: "Vector3", X: 0, Y: 0, Z: 0.5 },
			staticMappinDef: tdbid("Mappins.StaticPointOfInterestMappinDefinition"),
			typedVariant: handle({ $type: "gamemappinsCommonVariant", variant: ICONS[v.mapMarker.icon] }),
		},
		offset: { $type: "Vector3", X: 0, Y: 0, Z: 2 },
		staticNodeRef: nodeRef(v.refs.pin),
	})
	const group = handle({ $type: "gameJournalPointOfInterestGroup", id: "service_points", entries: [pin] })
	const folder = handle({ $type: "gameJournalPrimaryFolderEntry", id: "points_of_interest", entries: [group] })
	return toFile({ $type: "gameJournalResource", entry: handle({ $type: "gameJournalRootFolderEntry", id: "", entries: [folder] }) })
}

const jsonFile = (root) => toFile({ $type: "JsonResource", root: handle(root) })

const textFile = (v) => jsonFile({
	$type: "localizationPersistenceOnScreenEntries",
	entries: Object.values(v.texts).filter((text) => text.value).map((text) => ({
		$type: "localizationPersistenceOnScreenEntry",
		femaleVariant: text.value,
		maleVariant: "",
		primaryKey: "0",
		secondaryKey: text.key,
	})),
})

// The game keeps scene text apart from menu text: a map that names a file, and the file with the lines.
const subtitleMapFile = (v) => jsonFile({
	$type: "localizationPersistenceSubtitleMap",
	entries: [{
		$type: "localizationPersistenceSubtitleMapEntry",
		subtitleFile: resource(v.files.subtitles),
		subtitleGroup: cname("open_world"),
	}],
})

const subtitleFile = (v) => jsonFile({
	$type: "localizationPersistenceSubtitleEntries",
	entries: [{
		$type: "localizationPersistenceSubtitleEntry",
		femaleVariant: v.prompt,
		maleVariant: v.prompt,
		stringId: v.promptId,
	}],
})

// Moves the vendor's mouth: which animation file goes with their voice in this scene.
const lipmapFile = (v) => toFile({
	$type: "animLipsyncMapping",
	languageCodeName: cname("en-us"),
	sceneEntries: [{
		$type: "animLipsyncMappingSceneEntry",
		actorVoiceTags: [v.voices.vendor.voicetag],
		animSets: [resource(v.voices.vendor.lipsync)],
	}],
	scenePaths: [fnv1a64(v.files.scene)],
	scenePreviewPaths: [fnv1a64(v.files.scene + "preview")],
})

// Text files

const tweakFile = (v) => {
	const copiesShop = typeof v.stock === "string"
	const row = (item, amount) => {
		const type = amount.count !== undefined ? "Constant" : "Random"
		const numbers = amount.count !== undefined
			? ["          value: " + amount.count]
			: ["          min: " + amount.min, "          max: " + amount.max]
		return [
			"    - $type: gamedataVendorItem_Record",
			"      item: " + item,
			"      quantity:",
			"        - $type: gamedata" + type + "StatModifier_Record",
			"          modifierType: Additive",
			"          statType: BaseStats.Quantity",
			...numbers,
		]
	}
	return [
		"# Written by make_vendor.wscript. Run it again rather than editing this file.",
		"",
		"# Who the vendor is. The base is a vanilla shopkeeper: friendly, and never flees or fights.",
		v.records.character + ":",
		"  $base: Character.wat_kab_junkshop_01",
		"  entityTemplatePath: " + v.entity,
		"  appearanceName: " + v.appearance,
		"  affiliation: Factions." + v.faction,
		"  displayName: LocKey#" + v.texts.name.key,
		"  fullDisplayName: LocKey#" + v.texts.name.key,
		"  vendorID: " + v.records.vendor,
		"",
		"# What the shop is and what it sells.",
		v.records.vendor + ":",
		"  $base: " + (copiesShop ? v.stock : "Vendors.Foodshop"),
		"  vendorType: VendorType." + v.type,
		"  localizedName: LocKey#" + v.texts.name.key,
		"  inGameTimeToRestock: " + v.restockHours * 3600,
		...(v.buysFromPlayer ? [] : ["  customerInverseFilterTags: [NoSell]"]),
		...(copiesShop ? [] : [
			"  itemStock:",
			...row("Items.money", { count: v.money }),
			...v.stock.flatMap((entry) => row(entry.item, entry)),
		]),
		"",
	].join("\n")
}

const xlFile = (v) => [
	"streaming:",
	"  blocks:",
	"    - " + v.files.block,
	"",
	"quest:",
	"  phases:",
	"    - path: " + v.files.phase,
	"      parent: cyberpunk2077.quest",
	"",
	"localization:",
	"  onscreens:",
	"    en-us: " + v.files.text,
	...(v.ownPrompt ? ["  subtitles:", "    en-us: " + v.files.subtitleMap] : []),
	...(v.voices.vendor ? ["  lipmaps:", "    en-us: " + v.files.lipmap] : []),
	...(v.mapMarker ? ["", "journal:", "  - " + v.files.journal] : []),
	"",
].join("\n")

// The game titles a shop's marker by its icon, so own words need a script.
const markerScript = (v) => [
	"// Written by make_vendor.wscript. Run it again rather than editing this file.",
	"",
	"module " + v.id,
	"",
	"// The map's tooltip takes its words from the icon. This replaces them for this vendor's marker only.",
	"@wrapMethod(WorldMapTooltipController)",
	"public func SetData(const data: script_ref<WorldMapTooltipData>, menu: ref<WorldMapMenuGameController>) -> Void {",
	"  wrappedMethod(data, menu);",
	"  let entry: wref<JournalEntry> = Deref(data).journalEntry;",
	'  if !IsDefined(entry) || NotEquals(entry.GetId(), "' + v.id + '") {',
	"    return;",
	"  }",
	...(v.texts.title.value ? ['  inkTextRef.SetText(this.m_titleText, GetLocalizedTextByKey(n"' + v.texts.title.key + '"));'] : []),
	...(v.texts.description.value ? [
		'  inkTextRef.SetText(this.m_descText, GetLocalizedTextByKey(n"' + v.texts.description.key + '"));',
		"  inkWidgetRef.SetVisible(this.m_descText, true);",
		"  inkWidgetRef.SetVisible(this.m_lineBreak, true);",
	] : []),
	"}",
	"",
].join("\n")

// Lines

const readGameFile = (path) => {
	const file = wkit.GetFileFromArchive(path, OpenAs.GameFile)
	return file ? JSON.parse(wkit.GameFileToJson(file)) : null
}

// Everything the trade scene needs to replay a recorded line, read from the scene it was recorded for.
const findLine = (setting, wanted, errors) => {
	const problem = (text) => {
		errors.push(wanted + "Line: " + text)
		return null
	}
	if (setting === null) {
		return null
	}
	if (typeof setting?.id !== "string" || typeof setting?.scene !== "string") {
		return problem('needs { id: "...", scene: "..." }, both in quotes, or null')
	}
	const file = readGameFile(setting.scene)
	if (!file) {
		return problem("no such scene in the game: " + setting.scene)
	}
	const scene = file.Data.RootChunk
	const line = scene.screenplayStore.lines.find((entry) => entry.locstringId.ruid === setting.id)
	if (!line) {
		return problem(setting.id + " is not in " + setting.scene)
	}
	const isPlayer = scene.playerActors.some((actor) => actor.actorId.id === line.speaker.id)
	if (isPlayer !== (wanted === "player")) {
		return problem(setting.id + (isPlayer ? " is spoken by V, not by a vendor" : " is not spoken by V"))
	}
	let duration = 0
	const measure = (value) => {
		if (value === null || typeof value !== "object") {
			return
		}
		if (value.$type === "scnDialogLineEvent" && value.screenplayLineId.id === line.itemId.id) {
			duration = Math.max(duration, value.duration)
		}
		Object.values(value).forEach(measure)
	}
	measure(scene.sceneGraph)
	if (duration === 0) {
		return problem(setting.id + " is in that scene but never played there, so its length is unknown. Pick another line")
	}
	const result = {
		id: setting.id,
		duration: duration,
		femaleAnimation: line.femaleLipsyncAnimationName.$value,
		maleAnimation: line.maleLipsyncAnimationName.$value,
	}
	if (isPlayer) {
		return result
	}
	const voicetag = scene.actors.find((actor) => actor.actorId.id === line.speaker.id).voicetagId.id
	const lipmap = readGameFile("base\\localization\\en-us.lipmap").Data.RootChunk
	const entry = lipmap.sceneEntries[lipmap.scenePaths.indexOf(fnv1a64(setting.scene))]
	const lipsync = entry?.animSets[entry.actorVoiceTags.indexOf(voicetag)]?.DepotPath.$value
	return lipsync ? { ...result, voicetag, lipsync } : problem(setting.id + " has no mouth animation. Pick another line")
}

// Checks: each of these mistakes makes a vendor that silently does not work.

const check = (v) => {
	const errors = []
	const warnings = []
	const isNumber = (value) => typeof value === "number" && Number.isFinite(value)
	const isCount = (value) => Number.isInteger(value) && value >= 0

	if (!/^[a-z][a-z0-9]*_[a-z0-9_]+$/.test(v.id)) {
		errors.push('id "' + v.id + '": use lower case letters, digits and _, with your own name first, such as "yourname_fruit_stand"')
	}
	if (typeof v.name !== "string" || v.name.trim() === "") {
		errors.push("name is empty")
	}
	if (!["x", "y", "z", "yaw"].every((axis) => isNumber(v.position?.[axis]))) {
		errors.push("position needs x, y, z and yaw, all numbers")
	}
	if (!TYPES.includes(v.type)) {
		errors.push('type "' + v.type + '" is not one of: ' + TYPES.join(", "))
	}
	const isText = (value) => typeof value === "string" && value.trim() !== ""
	if (!isText(v.prompt)) {
		errors.push("prompt is empty")
	}
	if (v.mapMarker !== null) {
		if (!Object.keys(ICONS).includes(v.mapMarker?.icon)) {
			errors.push('mapMarker icon "' + v.mapMarker?.icon + '" is not one of: ' + Object.keys(ICONS).join(", "))
		}
		for (const key of ["title", "description"]) {
			if (v.mapMarker?.[key] !== null && !isText(v.mapMarker?.[key])) {
				errors.push("mapMarker " + key + " needs your own words, or null")
			}
		}
	}
	if (!isText(v.faction)) {
		errors.push("faction is empty")
	}
	if (!isCount(v.money)) {
		errors.push("money must be a whole number, 0 or more")
	}
	if (typeof v.buysFromPlayer !== "boolean") {
		errors.push("buysFromPlayer must be true or false")
	}
	if (!isNumber(v.restockHours) || v.restockHours <= 0) {
		errors.push("restockHours must be more than 0")
	}
	if (typeof v.stock === "string") {
		if (!/^Vendors\.\w+$/.test(v.stock)) {
			errors.push('stock "' + v.stock + '" is not a shop id, such as "Vendors.wbr_hil_clothingshop_01"')
		}
	} else if (!Array.isArray(v.stock) || v.stock.length === 0) {
		errors.push("stock is empty")
	}

	// Mod-made records and files are not in WolvenKit's copy of the game, so a miss there is only a warning.
	const canCheckRecords = Boolean(wkit.GetRecord("Items.money"))
	if (canCheckRecords && isText(v.faction) && !wkit.GetRecord("Factions." + v.faction)) {
		warnings.push('faction "' + v.faction + '" is not in the base game. Check the spelling, unless a mod adds it')
	}
	if (canCheckRecords && typeof v.stock === "string" && !wkit.GetRecord(v.stock)) {
		warnings.push("stock " + v.stock + ": not a base game shop. Check the spelling, unless a mod adds it")
	}
	for (const entry of Array.isArray(v.stock) ? v.stock : []) {
		const exact = isCount(entry.count) && entry.count > 0 && entry.min === undefined && entry.max === undefined
		const random = entry.count === undefined && isCount(entry.min) && isCount(entry.max) && entry.min <= entry.max && entry.max > 0
		if (!exact && !random) {
			errors.push("stock " + entry.item + ": give count, or min and max")
		}
		if (canCheckRecords && !wkit.GetRecord(entry.item)) {
			warnings.push("stock " + entry.item + ": not a base game item. Check the spelling, unless a mod adds it")
		}
	}
	if (!canCheckRecords) {
		warnings.push("WolvenKit has no TweakDB loaded, so item, shop and faction names were not checked")
	}

	if (!wkit.FileExistsInArchive(v.workspot)) {
		warnings.push("workspot is not a base game file: " + v.workspot)
	}
	const entity = readGameFile(v.entity)
	if (!entity) {
		warnings.push("entity is not a base game file, so appearance was not checked: " + v.entity)
	} else {
		const names = entity.Data.RootChunk.appearances.map((appearance) => appearance.name.$value)
		if (!names.includes(v.appearance)) {
			errors.push('appearance "' + v.appearance + '" is not in that entity. It has: ' + names.join(", "))
		}
	}
	return { errors, warnings }
}

const run = (settings) => {
	const { errors, warnings } = check(settings)
	const voices = {
		player: findLine(settings.playerLine, "player", errors),
		vendor: findLine(settings.vendorLine, "vendor", errors),
	}
	warnings.forEach((text) => Logger.Warning(text))
	if (errors.length > 0) {
		errors.forEach((text) => Logger.Error(text))
		Logger.Error("Nothing was written. Fix the lines above and run again.")
		return
	}

	const id = settings.id
	const key = id.replaceAll("_", "-")
	const ownPrompt = !/^\d{15,20}$/.test(settings.prompt)
	const v = {
		...settings,
		voices: voices,
		ownPrompt: ownPrompt,
		promptId: ownPrompt ? newId(id + "_prompt") : settings.prompt,
		texts: {
			name: { key: key + "-name", value: settings.name },
			title: { key: key + "-marker-title", value: settings.mapMarker?.title },
			description: { key: key + "-marker-description", value: settings.mapMarker?.description },
		},
		records: { character: "Character." + id, vendor: "Vendors." + id },
		refs: {
			community: "$/mod/#" + id + "_community",
			spot: "$/mod/#" + id + "_spot",
			pin: "$/mod/#" + id + "_pin",
			registry: "$/mod/#" + id + "_registry",
		},
		files: {
			block: id + "\\all.streamingblock",
			place: id + "\\sectors\\place.streamingsector",
			registry: id + "\\sectors\\always_loaded.streamingsector",
			phase: id + "\\quest\\vendor.questphase",
			scene: id + "\\quest\\trade.scene",
			journal: id + "\\journal\\map_pin.journal",
			text: id + "\\localization\\en-us.json",
			subtitleMap: id + "\\localization\\subtitles.json",
			subtitles: id + "\\localization\\trade_lines.json",
			lipmap: id + "\\localization\\en-us.lipmap",
		},
	}

	const files = {
		[v.files.block]: blockFile(v),
		[v.files.place]: placeSector(v),
		[v.files.registry]: registrySector(v),
		[v.files.phase]: phaseFile(v),
		[v.files.scene]: sceneFile(v),
		[v.files.text]: textFile(v),
		...(v.mapMarker ? { [v.files.journal]: journalFile(v) } : {}),
		...(ownPrompt ? { [v.files.subtitleMap]: subtitleMapFile(v), [v.files.subtitles]: subtitleFile(v) } : {}),
		...(voices.vendor ? { [v.files.lipmap]: lipmapFile(v) } : {}),
	}
	for (const [path, file] of Object.entries(files)) {
		wkit.SaveToProject(path, file)
	}
	const textFiles = {
		["r6\\tweaks\\" + id + "\\" + id + ".yaml"]: tweakFile(v),
		["archive\\pc\\mod\\" + id + ".xl"]: xlFile(v),
		...(v.texts.title.value || v.texts.description.value ? { ["r6\\scripts\\" + id + "\\" + id + ".reds"]: markerScript(v) } : {}),
	}
	for (const [path, text] of Object.entries(textFiles)) {
		wkit.SaveToResources(path, text)
	}
	const count = Object.keys(files).length + Object.keys(textFiles).length
	Logger.Success(v.name + ": " + count + " files written. Pack the project and install it.")
}

// The trade scene: V walks up, "What're you selling?" shows, V says their line and the shop opens.
// Cut down from the Kabuki junk shop's scene. Its lipsync sets, performer table and voice tags must
// stay: the game crashes when V speaks without them.
const SCENE = `{"$type":"scnSceneResource","actors":[{"$type":"scnActorDef","acquisitionPlan":"community","actorId":{"$type":"scnActorId","id":0},"actorName":"%ENTRY%","animSets":[],"bodyCinematicAnimSets":[],"communityParams":{"$type":"scnCommunityParams","entryName":{"$type":"CName","$storage":"string","$value":"%ENTRY%"},"forceMaxVisibility":0,"reference":{"$type":"NodeRef","$storage":"string","$value":"%COMMUNITY%"}},"cyberwareAnimSets":[],"cyberwareCinematicAnimSets":[],"deformationAnimSets":[],"dynamicAnimSets":[],"facialAnimSets":[],"facialCinematicAnimSets":[],"findActorInContextParams":{"$type":"scnFindEntityInContextParams","contextActorName":{"$type":"CName","$storage":"string","$value":"None"},"contextualName":"Player","forceMaxVisibility":0,"specRecordId":{"$type":"TweakDBID","$storage":"uint64","$value":"0"},"voiceVagId":{"$type":"scnVoicetagId","id":"0"}},"findActorInWorldParams":{"$type":"scnFindEntityInWorldParams","actorRef":{"$type":"gameEntityReference","dynamicEntityUniqueName":{"$type":"CName","$storage":"string","$value":"None"},"names":[],"reference":{"$type":"NodeRef","$storage":"uint64","$value":"0"},"sceneActorContextName":{"$type":"CName","$storage":"string","$value":"None"},"slotName":{"$type":"CName","$storage":"string","$value":"None"},"type":"EntityRef"},"forceMaxVisibility":0},"holocallInitScn":{"DepotPath":{"$type":"ResourcePath","$storage":"uint64","$value":"0"},"Flags":"Soft"},"lipsyncAnimSet":{"$type":"scnLipsyncAnimSetSRRefId","id":0},"spawnDespawnParams":{"$type":"scnSpawnDespawnEntityParams","alwaysSpawned":0,"appearance":{"$type":"CName","$storage":"string","$value":"None"},"dynamicEntityUniqueName":{"$type":"CName","$storage":"string","$value":"None"},"findInWorld":0,"forceMaxVisibility":0,"isEnabled":1,"itemOwnerId":{"$type":"scnPerformerId","id":4294967040},"keepAlive":0,"prefetchAppearance":0,"spawnMarker":{"$type":"CName","$storage":"string","$value":"None"},"spawnMarkerNodeRef":{"$type":"NodeRef","$storage":"uint64","$value":"0"},"spawnMarkerType":"Local","spawnOffset":{"$type":"Transform","orientation":{"$type":"Quaternion","i":0,"j":0,"k":0,"r":1},"position":{"$type":"Vector4","W":0,"X":0,"Y":0,"Z":0}},"spawnOnStart":1,"specRecordId":{"$type":"TweakDBID","$storage":"uint64","$value":"0"},"validateSpawnPostion":1},"spawnSetParams":{"$type":"scnSpawnSetParams","entryName":{"$type":"CName","$storage":"string","$value":"None"},"forceMaxVisibility":0,"reference":{"$type":"NodeRef","$storage":"uint64","$value":"0"}},"spawnerParams":{"$type":"scnSpawnerParams","forceMaxVisibility":0,"reference":{"$type":"NodeRef","$storage":"uint64","$value":"0"}},"specAppearance":{"$type":"CName","$storage":"string","$value":"default"},"specCharacterRecordId":{"$type":"TweakDBID","$storage":"uint64","$value":"0"},"voicetagId":{"$type":"scnVoicetagId","id":"1624173162010260268"}}],"cookingPlatform":"PLATFORM_PC","debugSymbols":{"$type":"scnDebugSymbols","performersDebugSymbols":[{"$type":"scnPerformerSymbol","editorPerformerId":"1865110459617398784","entityRef":{"$type":"gameEntityReference","dynamicEntityUniqueName":{"$type":"CName","$storage":"string","$value":"None"},"names":[{"$type":"CName","$storage":"string","$value":"%ENTRY%"}],"reference":{"$type":"NodeRef","$storage":"string","$value":"%COMMUNITY%"},"sceneActorContextName":{"$type":"CName","$storage":"string","$value":"None"},"slotName":{"$type":"CName","$storage":"string","$value":"None"},"type":"EntityRef"},"performerId":{"$type":"scnPerformerId","id":1}},{"$type":"scnPerformerSymbol","editorPerformerId":"1865110420224495616","entityRef":{"$type":"gameEntityReference","dynamicEntityUniqueName":{"$type":"CName","$storage":"string","$value":"None"},"names":[],"reference":{"$type":"NodeRef","$storage":"string","$value":"#player"},"sceneActorContextName":{"$type":"CName","$storage":"string","$value":"None"},"slotName":{"$type":"CName","$storage":"string","$value":"None"},"type":"EntityRef"},"performerId":{"$type":"scnPerformerId","id":257}}],"sceneEventsDebugSymbols":[],"sceneNodesDebugSymbols":[],"workspotsDebugSymbols":[]},"effectDefinitions":[],"effectInstances":[],"entryPoints":[{"$type":"scnEntryPoint","name":{"$type":"CName","$storage":"string","$value":"%START%"},"nodeId":{"$type":"scnNodeId","id":4}}],"executionTagEntries":[],"executionTags":[],"exitPoints":[],"interruptionScenarios":[{"$type":"scnInterruptionScenario","enabled":1,"forcePlayReturnLine":1,"id":{"$type":"scnInterruptionScenarioId","id":0},"interruptConditions":[{"HandleId":"0","Data":{"$type":"scnCheckSpeakersDistanceInterruptCondition","params":{"$type":"scnCheckSpeakersDistanceInterruptConditionParams","comparisonType":"Greater","distance":6}}}],"interruptionSpammingSafeguard":0,"name":{"$type":"CName","$storage":"string","$value":"Default"},"playInterruptLine":1,"playingLinesBehavior":"Default","postInterruptSignalFactCondition":null,"postInterruptSignalTimeDelay":0,"postReturnSignalFactCondition":null,"postReturnSignalTimeDelay":0,"queueName":{"$type":"CName","$storage":"string","$value":"None"},"returnConditions":[{"HandleId":"1","Data":{"$type":"scnCheckSpeakersDistanceReturnCondition","params":{"$type":"scnCheckSpeakersDistanceReturnConditionParams","comparisonType":"Less","distance":5}}}],"talkOnReturn":0},{"$type":"scnInterruptionScenario","enabled":1,"forcePlayReturnLine":0,"id":{"$type":"scnInterruptionScenarioId","id":1},"interruptConditions":[{"HandleId":"2","Data":{"$type":"scnCheckPlayerCombatInterruptCondition","params":{"$type":"scnCheckPlayerCombatInterruptConditionParams","isInCombat":1}}}],"interruptionSpammingSafeguard":0,"name":{"$type":"CName","$storage":"string","$value":"combat"},"playInterruptLine":1,"playingLinesBehavior":"Default","postInterruptSignalFactCondition":null,"postInterruptSignalTimeDelay":0,"postReturnSignalFactCondition":null,"postReturnSignalTimeDelay":0,"queueName":{"$type":"CName","$storage":"string","$value":"None"},"returnConditions":[{"HandleId":"3","Data":{"$type":"scnCheckPlayerCombatReturnCondition","params":{"$type":"scnCheckPlayerCombatReturnConditionParams","isInCombat":0}}}],"talkOnReturn":1}],"locStore":{"$type":"scnlocLocStoreEmbedded","vdEntries":[{"$type":"scnlocLocStoreEmbeddedVariantDescriptorEntry","localeId":"db_db","locstringId":{"$type":"scnlocLocstringId","ruid":"1865109678755434496"},"signature":{"$type":"scnlocSignature","val":"3"},"variantId":{"$type":"scnlocVariantId","ruid":"2220205442310053888"},"vpeIndex":29},{"$type":"scnlocLocStoreEmbeddedVariantDescriptorEntry","localeId":"db_db","locstringId":{"$type":"scnlocLocstringId","ruid":"1865109678755434496"},"signature":{"$type":"scnlocSignature","val":"3"},"variantId":{"$type":"scnlocVariantId","ruid":"1865109678755434500"},"vpeIndex":27},{"$type":"scnlocLocStoreEmbeddedVariantDescriptorEntry","localeId":"db_db","locstringId":{"$type":"scnlocLocstringId","ruid":"1865109678788988928"},"signature":{"$type":"scnlocSignature","val":"3"},"variantId":{"$type":"scnlocVariantId","ruid":"1865109678788988932"},"vpeIndex":0},{"$type":"scnlocLocStoreEmbeddedVariantDescriptorEntry","localeId":"pl_pl","locstringId":{"$type":"scnlocLocstringId","ruid":"1865109678755434496"},"signature":{"$type":"scnlocSignature","val":"3"},"variantId":{"$type":"scnlocVariantId","ruid":"1865109678755434504"},"vpeIndex":28},{"$type":"scnlocLocStoreEmbeddedVariantDescriptorEntry","localeId":"pl_pl","locstringId":{"$type":"scnlocLocstringId","ruid":"1865109678788988928"},"signature":{"$type":"scnlocSignature","val":"3"},"variantId":{"$type":"scnlocVariantId","ruid":"1979206481152294912"},"vpeIndex":1}],"vpEntries":[{"$type":"scnlocLocStoreEmbeddedVariantPayloadEntry","content":"Asks vendor to use his services","variantId":{"$type":"scnlocVariantId","ruid":"1865109678788988932"}},{"$type":"scnlocLocStoreEmbeddedVariantPayloadEntry","content":"Co można u ciebie kupić?","variantId":{"$type":"scnlocVariantId","ruid":"1979206481152294912"}},{"$type":"scnlocLocStoreEmbeddedVariantPayloadEntry","content":"Ask vendor to use his services","variantId":{"$type":"scnlocVariantId","ruid":"1865109678755434500"}},{"$type":"scnlocLocStoreEmbeddedVariantPayloadEntry","content":"Co sprzedajesz?","variantId":{"$type":"scnlocVariantId","ruid":"1865109678755434504"}},{"$type":"scnlocLocStoreEmbeddedVariantPayloadEntry","content":"","variantId":{"$type":"scnlocVariantId","ruid":"2220205442310053888"}}]},"localMarkers":[],"notablePoints":[{"$type":"scnNotablePoint","name":{"$type":"CName","$storage":"string","$value":"vendor_hub"},"nodeId":{"$type":"scnNodeId","id":5}}],"playerActors":[{"$type":"scnPlayerActorDef","acquisitionPlan":"findInContext","actorId":{"$type":"scnActorId","id":1},"animSets":[],"bodyCinematicAnimSets":[],"cyberwareAnimSets":[],"cyberwareCinematicAnimSets":[],"deformationAnimSets":[],"dynamicAnimSets":[],"facialAnimSets":[],"facialCinematicAnimSets":[],"findActorInContextParams":{"$type":"scnFindEntityInContextParams","contextActorName":{"$type":"CName","$storage":"string","$value":"None"},"contextualName":"Player","forceMaxVisibility":0,"specRecordId":{"$type":"TweakDBID","$storage":"string","$value":"Character.Player_Puppet_Base"},"voiceVagId":{"$type":"scnVoicetagId","id":"0"}},"findNetworkPlayerParams":{"$type":"scnFindNetworkPlayerParams","networkId":0},"lipsyncAnimSet":{"$type":"scnLipsyncAnimSetSRRefId","id":1},"playerName":"Player","specAppearance":{"$type":"CName","$storage":"string","$value":"default"},"specCharacterRecordId":{"$type":"TweakDBID","$storage":"string","$value":"Character.Player_Puppet_Base"},"specTemplate":{"$type":"CName","$storage":"string","$value":"(None)"},"voicetagId":{"$type":"scnVoicetagId","id":"1103967280742240864"}}],"props":[],"referencePoints":[],"resouresReferences":{"$type":"scnSRRefCollection","cinematicAnimNames":[],"cinematicAnimSets":[],"dynamicAnimNames":[],"dynamicAnimSets":[],"gameplayAnimNames":[],"gameplayAnimSets":[],"lipsyncAnimSets":[{"$type":"scnLipsyncAnimSetSRRef","asyncRefLipsyncAnimSet":{"DepotPath":{"$type":"ResourcePath","$storage":"string","$value":"base\\\\open_world\\\\vendors\\\\watson\\\\kabuki\\\\wat_kab_junkshop_01\\\\lipsync\\\\en\\\\wat_kab_junkshop_01\\\\civ_low_m_04_enus_30_fat.anims"},"Flags":"Soft"},"lipsyncAnimSet":{"DepotPath":{"$type":"ResourcePath","$storage":"uint64","$value":"0"},"Flags":"Default"}},{"$type":"scnLipsyncAnimSetSRRef","asyncRefLipsyncAnimSet":{"DepotPath":{"$type":"ResourcePath","$storage":"string","$value":"base\\\\open_world\\\\vendors\\\\watson\\\\kabuki\\\\wat_kab_junkshop_01\\\\lipsync\\\\en\\\\wat_kab_junkshop_01\\\\v.anims"},"Flags":"Soft"},"lipsyncAnimSet":{"DepotPath":{"$type":"ResourcePath","$storage":"uint64","$value":"0"},"Flags":"Default"}}],"ridAnimSets":[],"ridAnimationContainers":[],"ridAnimations":[],"ridCameraAnimations":[],"ridCyberwareAnimSets":[],"ridDeformationAnimSets":[],"ridFacialAnimSets":[]},"ridResources":[],"sceneCategoryTag":"vendorsOpenWorld","sceneGraph":{"HandleId":"4","Data":{"$type":"scnSceneGraph","endNodes":[],"graph":[{"HandleId":"5","Data":{"$type":"scnStartNode","ffStrategy":"automatic","nodeId":{"$type":"scnNodeId","id":4},"outputSockets":[{"$type":"scnOutputSocket","destinations":[{"$type":"scnInputSocketId","isockStamp":{"$type":"scnInputSocketStamp","name":0,"ordinal":0},"nodeId":{"$type":"scnNodeId","id":5}}],"stamp":{"$type":"scnOutputSocketStamp","name":0,"ordinal":0}}]}},{"HandleId":"6","Data":{"$type":"scnChoiceNode","alwaysUseBrainGender":0,"ataParams":{"$type":"scnChoiceNodeNsAttachToActorParams","actorId":{"$type":"scnActorId","id":0},"visualizerStyle":"onScreen"},"atgoParams":{"$type":"scnChoiceNodeNsAttachToGameObjectParams","nodeRef":{"$type":"NodeRef","$storage":"uint64","$value":"0"},"visualizerStyle":"inWorld"},"atpParams":{"$type":"scnChoiceNodeNsAttachToPropParams","propId":{"$type":"scnPropId","id":4294967295},"visualizerStyle":"inWorld"},"atsParams":{"$type":"scnChoiceNodeNsAttachToScreenParams"},"atwParams":{"$type":"scnChoiceNodeNsAttachToWorldParams","customEntityRadius":0,"entityOrientation":{"$type":"Quaternion","i":0,"j":0,"k":0,"r":1},"entityPosition":{"$type":"Vector3","X":0,"Y":0,"Z":0},"visualizerStyle":"onScreen"},"choiceFlags":"0","choiceGroup":{"$type":"CName","$storage":"string","$value":"None"},"choicePriority":0,"cpoHoldInputActionSection":0,"customPersistentLine":{"$type":"scnscreenplayItemId","id":4294967040},"displayNameOverride":"","doNotTurnOffPreventionSystem":0,"ffStrategy":"automatic","forceAttachToScreenCondition":null,"hubPriority":0,"interruptCapability":"Interruptable","interruptionSpeakerOverride":{"$type":"scnActorId","id":4294967295},"localizedDisplayNameOverride":{"unk1":"0","value":""},"lookAtParams":{"HandleId":"7","Data":{"$type":"scnChoiceNodeNsAdaptiveLookAtParams","auxiliaryRelativePoint":{"$type":"Vector3","X":0,"Y":0,"Z":0},"blendLimit":0.300000012,"distantSlotName":{"$type":"CName","$storage":"string","$value":"Chest"},"nearbySlotName":{"$type":"CName","$storage":"string","$value":"Head"},"referencePointFullEffectAngle":0,"referencePointFullEffectDistance":5,"referencePointNoEffectAngle":63,"referencePointNoEffectDistance":0,"referencePoints":[]}},"mappinParams":{"HandleId":"8","Data":{"$type":"scnChoiceNodeNsMappinParams","locationType":"Nameplate","mappinSettings":{"$type":"TweakDBID","$storage":"string","$value":"MappinUISettings.SceneDialogNPCSettings"}}},"mode":"attachToActor","nodeId":{"$type":"scnNodeId","id":5},"options":[{"$type":"scnChoiceNodeOption","blueline":0,"bluelineCondition":null,"caption":{"$type":"CName","$storage":"string","$value":"None"},"emphasisCondition":null,"exDataFlags":0,"gameplayAction":{"$type":"TweakDBID","$storage":"uint64","$value":"0"},"iconCondition":null,"iconTagIds":[{"$type":"TweakDBID","$storage":"string","$value":"ChoiceCaptionParts.OpenVendorIcon"}],"isFixedAsRead":0,"isSingleChoice":0,"mappinReferencePointId":{"$type":"scnReferencePointId","id":4294967295},"questCondition":null,"screenplayOptionId":{"$type":"scnscreenplayItemId","id":2},"timedCondition":null,"timedParams":null,"triggerCondition":null,"type":{"$type":"gameinteractionsChoiceTypeWrapper","properties":1}}],"outputSockets":[{"$type":"scnOutputSocket","destinations":[{"$type":"scnInputSocketId","isockStamp":{"$type":"scnInputSocketStamp","name":0,"ordinal":0},"nodeId":{"$type":"scnNodeId","id":6}}],"stamp":{"$type":"scnOutputSocketStamp","name":0,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":0,"ordinal":1}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":1,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":2,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":3,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":4,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":5,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":6,"ordinal":0}}],"persistentLineEvents":[],"reminderCondition":null,"reminderParams":{"HandleId":"9","Data":{"$type":"scnChoiceNodeNsActorReminderParams","cutReminderEnabled":0,"reminderActor":{"$type":"scnActorId","id":0},"useCustomReminder":0,"waitTimeForLooping":{"$type":"scnSceneTime","stu":60000},"waitTimeForReminderA":{"$type":"scnSceneTime","stu":10000},"waitTimeForReminderB":{"$type":"scnSceneTime","stu":20000},"waitTimeForReminderC":{"$type":"scnSceneTime","stu":30000},"waitTimeToCutReminder":0}},"shapeParams":{"HandleId":"10","Data":{"$type":"scnInteractionShapeParams","activationBaseLength":1,"activationHeight":3,"activationYawLimit":180,"customActivationRange":3.29999995,"customIndicationRange":3.29999995,"offset":{"$type":"Vector3","X":0,"Y":0,"Z":0},"preset":"normal","rotation":{"$type":"Quaternion","i":0,"j":0,"k":0,"r":1}}},"timedParams":null,"timedSectionCondition":null}},{"HandleId":"11","Data":{"$type":"scnSectionNode","actorBehaviors":[{"$type":"scnSectionInternalsActorBehavior","actorId":{"$type":"scnActorId","id":1},"behaviorMode":"OnlyIfAlive"},{"$type":"scnSectionInternalsActorBehavior","actorId":{"$type":"scnActorId","id":0},"behaviorMode":"OnlyIfAlive"}],"events":[{"HandleId":"12","Data":{"$type":"scnDialogLineEvent","additionalSpeakers":{"$type":"scnAdditionalSpeakers","executionTag":0,"role":"Full","speakers":[]},"duration":1808,"executionTagFlags":0,"id":{"$type":"scnSceneEventId","id":"1979202658513960960"},"scalingData":null,"screenplayLineId":{"$type":"scnscreenplayItemId","id":1},"startTime":0,"type":"0","visualStyle":"regular","voParams":{"$type":"scnDialogLineVoParams","alwaysUseBrainGender":0,"customVoEvent":{"$type":"CName","$storage":"string","$value":"None"},"disableHeadMovement":0,"ignoreSpeakerIncapacitation":0,"isHolocallSpeaker":0,"voContext":"Vo_Context_Quest","voExpression":"Vo_Expression_Spoken"}}}],"ffStrategy":"automatic","isFocusClue":0,"nodeId":{"$type":"scnNodeId","id":6},"outputSockets":[{"$type":"scnOutputSocket","destinations":[{"$type":"scnInputSocketId","isockStamp":{"$type":"scnInputSocketStamp","name":0,"ordinal":1},"nodeId":{"$type":"scnNodeId","id":8}}],"stamp":{"$type":"scnOutputSocketStamp","name":0,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":1,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":2,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":3,"ordinal":0}},{"$type":"scnOutputSocket","destinations":[],"stamp":{"$type":"scnOutputSocketStamp","name":4,"ordinal":0}}],"sectionDuration":{"$type":"scnSceneTime","stu":2008}}},{"HandleId":"13","Data":{"$type":"scnQuestNode","ffStrategy":"automatic","isockMappings":[{"$type":"CName","$storage":"string","$value":"CutDestination"},{"$type":"CName","$storage":"string","$value":"In"}],"nodeId":{"$type":"scnNodeId","id":8},"osockMappings":[{"$type":"CName","$storage":"string","$value":"Out"}],"outputSockets":[{"$type":"scnOutputSocket","destinations":[{"$type":"scnInputSocketId","isockStamp":{"$type":"scnInputSocketStamp","name":0,"ordinal":0},"nodeId":{"$type":"scnNodeId","id":5}}],"stamp":{"$type":"scnOutputSocketStamp","name":0,"ordinal":0}}],"questNode":{"HandleId":"14","Data":{"$type":"questUIManagerNodeDefinition","id":8,"sockets":[{"HandleId":"15","Data":{"$type":"questSocketDefinition","connections":[],"name":{"$type":"CName","$storage":"string","$value":"CutDestination"},"type":"CutDestination"}},{"HandleId":"16","Data":{"$type":"questSocketDefinition","connections":[],"name":{"$type":"CName","$storage":"string","$value":"In"},"type":"Input"}},{"HandleId":"17","Data":{"$type":"questSocketDefinition","connections":[],"name":{"$type":"CName","$storage":"string","$value":"Out"},"type":"Output"}}],"type":{"HandleId":"18","Data":{"$type":"questVendorPanel_NodeType","assetsLibrary":"","objectRef":{"$type":"gameEntityReference","dynamicEntityUniqueName":{"$type":"CName","$storage":"string","$value":"None"},"names":[{"$type":"CName","$storage":"string","$value":"%ENTRY%"}],"reference":{"$type":"NodeRef","$storage":"string","$value":"%COMMUNITY%"},"sceneActorContextName":{"$type":"CName","$storage":"string","$value":"None"},"slotName":{"$type":"CName","$storage":"string","$value":"None"},"type":"EntityRef"},"openVendorPanel":1,"rootItemName":{"$type":"CName","$storage":"string","$value":"None"},"scenarioName":{"$type":"CName","$storage":"string","$value":"MenuScenario_Vendor"},"vendorId":"%VENDOR%"}}}}}}],"startNodes":[{"$type":"scnNodeId","id":4}]}},"sceneSolutionHash":{"$type":"scnSceneSolutionHash","sceneSolutionHash":{"$type":"scnSceneSolutionHashHash","sceneSolutionHashDate":"0"}},"screenplayStore":{"$type":"scnscreenplayStore","lines":[{"$type":"scnscreenplayDialogLine","addressee":{"$type":"scnActorId","id":0},"femaleLipsyncAnimationName":{"$type":"CName","$storage":"string","$value":"f_19E2335EFF5C5000"},"itemId":{"$type":"scnscreenplayItemId","id":1},"locstringId":{"$type":"scnlocLocstringId","ruid":"1865109678788988928"},"maleLipsyncAnimationName":{"$type":"CName","$storage":"string","$value":"m_19E2335EFF5C5000"},"speaker":{"$type":"scnActorId","id":1},"usage":{"$type":"scnscreenplayLineUsage","playerGenderMask":{"$type":"scnGenderMask","mask":3}}}],"options":[{"$type":"scnscreenplayChoiceOption","itemId":{"$type":"scnscreenplayItemId","id":2},"locstringId":{"$type":"scnlocLocstringId","ruid":"1865109678755434496"},"usage":{"$type":"scnscreenplayOptionUsage","playerGenderMask":{"$type":"scnGenderMask","mask":3}}}]},"version":5,"voInfo":[],"workspotInstances":[],"workspots":[]}`

run(VENDOR)
