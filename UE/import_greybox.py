import unreal, os, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
files = [os.path.join(ROOT, "World/blockout/stage0_slice_v02.glb")]
for pat in ["Assets/greybox/vehicles/*/*/*.glb","Assets/greybox/characters/*.glb","Assets/greybox/props/*.glb"]:
    files += sorted(glob.glob(os.path.join(ROOT, pat)))
def dest_for(f):
    rel = os.path.relpath(f, ROOT).replace("\\","/")
    if rel.startswith("World/"): return "/Game/Greybox/World"
    parts = rel.split("/")[2:-1]
    if parts[0] == "vehicles": return "/Game/Greybox/Vehicles/" + "/".join(parts[1:])
    return "/Game/Greybox/" + parts[0].capitalize()
mgr = unreal.InterchangeManager.get_interchange_manager_scripted()
ok, fail = [], []
for f in files:
    d = dest_for(f)
    unreal.log("IMPORTING %s -> %s" % (f, d))
    try:
        p = unreal.ImportAssetParameters()
        p.is_automated = True
        p.replace_existing = True
        res = mgr.import_asset(d, unreal.InterchangeManager.create_source_data(f), p)
        unreal.log("RESULT %s -> %s" % (f, res))
        (ok if res else fail).append((f, str(res)))
    except Exception as e:
        unreal.log_error("FAILED %s: %r" % (f, e)); fail.append((f, repr(e)))
unreal.EditorAssetLibrary.save_directory("/Game/Greybox", True, True)
assets = unreal.EditorAssetLibrary.list_assets("/Game/Greybox", True, False)
unreal.log("ASSETS_IN_GAME_GREYBOX %d" % len(assets))
for a in assets: unreal.log("ASSET " + a)
unreal.log("SUMMARY ok=%d fail=%d" % (len(ok), len(fail)))
for f,e in fail: unreal.log_error("FAILLIST %s %s" % (f,e))
