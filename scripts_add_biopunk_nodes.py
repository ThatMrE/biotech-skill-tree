#!/usr/bin/env python3
"""One-time, idempotent: adds five nodes that the Biopunk Lab class catalogue
needs (microscopy, mycology, plant tissue culture, DIY neuroscience,
molecular visualization) to the graph, detail files, nested fallback and
interview bank. Safe to re-run: existing ids are skipped."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
TREE = ROOT / "src/data/trees/synthetic-biology.json"
NODES = ROOT / "src/data/skill_nodes"
QS = ROOT / "src/data/interview_questions.json"
NESTED = ROOT / "data/synthetic-biology-tree.json"

NEW = [
    dict(id="microscopy", title="microscopy & staining", tree_title="Microscopy & Staining", pos=[-3.6, 26.6], deps=["sterile-technique"],
         level="beginner", lvl=2, time=60, project="Observation",
         desc="See cells: set up a compound microscope, make wet mounts, and read a Gram stain.",
         objectives=["focus a compound microscope from low to high power", "prepare a wet mount", "read a Gram stain result"],
         prereqs=["a compound microscope", "slides and cover slips"],
         tools=["compound microscope", "slides + cover slips", "Gram stain set", "phone adapter for photos"],
         steps=[("Set up the scope", "Start at the lowest objective, centre the sample, then step up in power and refocus with the fine knob only."),
                ("Make a wet mount", "Place a drop of sample on a slide and lower a cover slip at an angle to avoid bubbles."),
                ("Stain and read", "Follow a published Gram stain method and record cell shape and colour."),
                ("Capture", "Photograph through the eyepiece and note the magnification.")],
         submission="Submit a labelled micrograph with the magnification and, for bacteria, the Gram result.",
         resources=[("ASM: Gram stain protocol", "https://asm.org/protocols"), ("Microbus: microscope care and use", "https://www.microscope-microscope.org/basic/microscope-guide.htm"), ("Foldscope", "https://foldscope.com/")],
         kits=[("Foldscope paper microscope", "Foldscope", "https://foldscope.com/", "~$2-30", "Ultra-low-cost field microscope; good first build."),
               ("Gram stain kit", "Carolina", "https://www.carolina.com/", "~$20-40", "Crystal violet, iodine, decolouriser and safranin for teaching.")],
         q=("Under the microscope, a Gram-stained cell looks purple. What does that tell you?",
            ["It is Gram-negative", "It is Gram-positive: a thick peptidoglycan wall kept the crystal violet", "It is dead", "The stain failed"], 1,
            "Gram-positive cells keep the crystal violet-iodine complex in their thick wall and stay purple; Gram-negative cells lose it and take the pink counterstain.",
            "What step, if done for too long, turns Gram-positive cells pink?")),
    dict(id="mycology", title="mycology & mycelium materials", tree_title="Mycology & Mycelium Materials", pos=[-1.4, 26.6], deps=["sterile-technique"],
         level="beginner", lvl=2, time=120, project="Fungi",
         desc="Grow fungi on purpose: clean culture of edible mushrooms and mycelium grown into objects.",
         objectives=["explain mycelium, spawn and substrate", "keep a fungal culture clean", "grow and finish a mycelium object"],
         prereqs=["sterile technique"],
         tools=["grow bags or GIY substrate", "agar plates", "laminar flow hood or still-air box", "moulds"],
         steps=[("Pick a system", "Start with a commercial grow kit or pre-inoculated material from a supplier."),
                ("Work clean", "Hydrate and pack substrate in a clean space; contamination is the main failure."),
                ("Grow", "Let mycelium colonise in the dark at room temperature until white and firm."),
                ("Finish", "Unmould and dry or bake to stop growth, following the supplier's guide.")],
         submission="Photo of a grown and finished mycelium piece, or a clean colonised grow bag, with growth days noted.",
         resources=[("Grow.bio: GIY guides", "https://grow.bio/"), ("North Spore: cultivation guides", "https://northspore.com/pages/guides"), ("Bay Area Mycological Society", "https://bayareamushrooms.org/")],
         kits=[("Grow It Yourself kit", "Grow.bio", "https://grow.bio/products/giy-kit", "~$35", "Mycelium material, mould and instructions."),
               ("Oyster mushroom grow kit", "North Spore", "https://northspore.com/", "~$25-35", "Fruits edible mushrooms on a kitchen counter.")],
         q=("Your mycelium bag shows green patches after a week. What happened?",
            ["Normal mycelium colour", "Mould contamination, most often Trichoderma", "The mushrooms are fruiting", "Too much light"], 1,
            "Green patches are usually Trichoderma mould, a sign of contamination during hydration or packing.",
            "Which steps would you change to prevent it next time?")),
    dict(id="plant-tissue-culture", title="plant tissue culture", tree_title="Plant Tissue Culture", pos=[0.8, 26.6], deps=["media-plates"],
         level="intermediate", lvl=3, time=150, project="Plants",
         desc="Clone plants from tiny pieces of tissue on sterile media with plant hormones.",
         objectives=["make plant culture media", "sterilise explants without killing them", "move plantlets out to soil"],
         prereqs=["mixing media & pouring plates", "sterile technique"],
         tools=["MS media + agar", "plant growth regulators", "laminar flow hood", "culture vessels"],
         steps=[("Make media", "Prepare MS media with sugar, agar and the hormone ratio your source protocol calls for."),
                ("Sterilise explants", "Surface-sterilise the tissue as the source protocol says, then rinse well."),
                ("Plate", "Place explants on media in the hood and seal."),
                ("Acclimatise", "Move rooted plantlets to soil under a humidity dome.")],
         submission="Photo series of an explant from plating to rooted plantlet.",
         resources=[("Plant Cell Technology: starter guide", "https://www.plantcelltechnology.com/"), ("NCBE: plant tissue culture", "https://www.ncbe.reading.ac.uk/plant-tissue-culture")],
         kits=[("Tissue culture starter kit", "Plant Cell Technology", "https://www.plantcelltechnology.com/", "~$80", "MS media, agar, PPM and vessels."),
               ("Introduction to Plant Cell Culture", "Edvotek", "https://www.edvotek.com/", "~$180", "Classroom kit for 10 groups (African violet).")],
         q=("Your explants all go brown and die within a week, with no contamination. Most likely cause?",
            ["Too little sugar", "Over-harsh surface sterilisation or phenolic browning", "Too much light", "Wrong agar brand"], 1,
            "Clean but dead explants point to sterilant damage or phenolic browning; shorten exposure or add an antioxidant step.",
            "How would you test which one it is?")),
    dict(id="molecular-visualization", title="molecular visualization", tree_title="Molecular Visualization", pos=[3.0, 26.6], deps=["proteins101"],
         level="beginner", lvl=3, time=90, project="Structure",
         desc="Load, inspect and render protein structures from the PDB in PyMOL, ChimeraX or Blender.",
         objectives=["find a structure in the PDB", "render cartoon, surface and active-site views", "explain what a structure can and cannot show"],
         prereqs=["proteins 101"],
         tools=["PyMOL (open source) or ChimeraX", "RCSB PDB", "optional: Blender + Molecular Nodes"],
         steps=[("Find a structure", "Search the RCSB PDB and note method, resolution and organism."),
                ("Load and style", "Show cartoon, colour by chain, then show key residues as sticks."),
                ("Measure", "Measure a distance or highlight a binding site."),
                ("Render", "Ray-trace an image or animate a turn for a slide.")],
         submission="A rendered image of a protein with a caption naming the PDB ID and what the view shows.",
         resources=[("RCSB PDB-101", "https://pdb101.rcsb.org/"), ("PyMOL open-source", "https://pymol.org/"), ("Molecular Nodes for Blender", "https://bradyajohnston.github.io/MolecularNodes/")],
         kits=[("PyMOL open-source (online/free)", "Schrodinger / community", "https://pymol.org/", "free", "Desktop structure viewer."),
               ("UCSF ChimeraX (online/free)", "UCSF RBVI", "https://www.cgl.ucsf.edu/chimerax/", "free", "Free for non-commercial use.")],
         q=("A crystal structure is listed at 3.8 A resolution. What does that mean for your figure?",
            ["Atomic detail is reliable", "Side-chain positions are uncertain; trust the backbone more than side chains", "It is an NMR structure", "It is a predicted model"], 1,
            "At about 3.5 A and worse, side-chain placement is weak; draw conclusions from the fold, not exact contacts.",
            "Where in the PDB entry would you check the model's quality?")),
    dict(id="diy-neuroscience", title="diy neuroscience", tree_title="DIY Neuroscience", pos=[-1.4, 28.0], deps=["intro"],
         level="beginner", lvl=2, time=120, project="Neuro",
         desc="Record electrical signals from neurons and your own muscles, and connect brain structure to behaviour.",
         objectives=["explain an action potential", "record spikes or EMG with a low-cost amplifier", "relate brain regions to function"],
         prereqs=["none"],
         tools=["Backyard Brains SpikerBox", "laptop or phone with SpikeRecorder", "electrodes"],
         steps=[("Learn the signal", "Review how neurons fire and why electrodes pick up voltage changes."),
                ("Set up the amplifier", "Connect the SpikerBox and test with the recording app."),
                ("Record", "Follow a Backyard Brains experiment guide to record a signal."),
                ("Analyse", "Count spikes or measure EMG amplitude and compare conditions.")],
         submission="A screenshot of a recording with a short note on what changed between conditions.",
         resources=[("Backyard Brains experiments", "https://backyardbrains.com/experiments"), ("Allen Brain Atlas", "https://atlas.brain-map.org/"), ("Nilearn", "https://nilearn.github.io/")],
         kits=[("Neuron SpikerBox", "Backyard Brains", "https://backyardbrains.com/products/spikerBox", "~$130-250", "Records spikes from invertebrate neurons."),
               ("Muscle SpikerBox", "Backyard Brains", "https://backyardbrains.com/", "~$100-200", "Records your own EMG; no animal prep.")],
         q=("Why does a SpikerBox need a ground or reference electrode?",
            ["To power the amplifier", "To give a baseline so the amplifier measures the difference, cancelling shared noise", "To stimulate the neuron", "It does not need one"], 1,
            "Recording is differential: the reference sets the baseline, so noise common to both electrodes cancels out.",
            "What happens to the signal if the reference sits right next to the recording electrode?")),
]

def main():
    tree = json.loads(TREE.read_text()); ids = {n["id"] for n in tree["nodes"]}
    qs = json.loads(QS.read_text()); qids = {q["id"] for q in qs["questions"]}
    nested = json.loads(NESTED.read_text())
    for n in NEW:
        if n["id"] not in ids:
            tree["nodes"].append({"id": n["id"], "title": n["title"], "description": n["desc"], "defaultStatus": "available",
                                  "link": "/" + n["id"], "initialPosition": n["pos"], "dependencies": n["deps"]})
        intro_txt = n["desc"]
        det = {"treeId": "synthetic-biology", "id": n["id"], "title": {"name": n["title"], "level": n["lvl"]}, "project": n["project"],
               "video": {"url": ""}, "time": n["time"], "level": n["level"],
               "overview": {"description": intro_txt, "objectives": n["objectives"], "prerequisites": n["prereqs"]},
               "steps": {"description": intro_txt, "intro": intro_txt, "tools": n["tools"],
                         "estimatatedTime": {"setup": n["time"] // 4, "config": n["time"] // 2, "testing": n["time"] // 4},
                         "instructions": [{"title": t, "description": d} for t, d in n["steps"]]},
               "submission": {"description": n["submission"]},
               "resources": [{"title": t, "url": u} for t, u in n["resources"]],
               "kits": [dict(name=a, vendor=b, url=c, price=d, note=e, **({"diy": True} if "online" in a else {})) for a, b, c, d, e in n["kits"]]}
        (NODES / f"{n['id']}.json").write_text(json.dumps(det, indent=2, ensure_ascii=False) + "\n")
        qid = f"{n['id']}-q1"
        if qid not in qids:
            p, opts, ans, expl, probe = n["q"]
            qs["questions"].append({"id": qid, "nodeId": n["id"], "topic": n["tree_title"], "difficulty": "foundational",
                                    "prompt": p, "options": opts, "answer": ans, "explanation": expl, "probe": probe})
        if not any(c.get("id") == n["id"] for c in nested[0].get("children", [])):
            nested[0].setdefault("children", []).append({"name": n["tree_title"], "id": n["id"], "description": n["desc"], "isUnlocked": True})
    # use the same defaultStatus the rest of the graph uses
    statuses = {x.get("defaultStatus") for x in tree["nodes"]}
    if "available" not in statuses - {None} or True:
        common = max((s for s in statuses if s and s != "locked"), key=lambda s: sum(1 for x in tree["nodes"] if x.get("defaultStatus") == s))
        for x in tree["nodes"]:
            if x["id"] in {n["id"] for n in NEW}: x["defaultStatus"] = common
    TREE.write_text(json.dumps(tree, indent=2, ensure_ascii=False) + "\n")
    QS.write_text(json.dumps(qs, indent=2, ensure_ascii=False) + "\n")
    NESTED.write_text(json.dumps(nested, indent=2, ensure_ascii=False) + "\n")
    print("nodes:", len(tree["nodes"]), "questions:", len(qs["questions"]))

if __name__ == "__main__":
    main()
