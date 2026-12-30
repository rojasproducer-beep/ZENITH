import json
# Stage 0 slice v02 greybox. Units: metres. Box = center x,y; size sx,sy,sz (z from 0 unless z0 given)
B=[]
def box(id,kind,x,y,sx,sy,sz,z0=0): B.append(dict(id=id,kind=kind,x=x,y=y,sx=sx,sy=sy,sz=sz,z0=z0))
# ground + roads (vehicle lane >= 12m)
box("ground","ground",0,0,600,440,0.5,-0.5)
box("road_main","road",0,0,560,12,0.1)          # spawn -> extraction
box("road_east_n","road",200,-60,12,120,0.1)
box("road_east_s","road",200,-120,100,12,0.1)    # east_loop
box("road_east_c","road",150,-120,12,120,0.1)
box("road_arena","road",-80,-30,12,60,0.1)
# spawn
box("spawn_pad","zone",-250,0,30,30,0.2)
box("spawn_wall_n","wall",-250,22,40,2,4); box("spawn_wall_s","wall",-250,-22,40,2,4)
# arena_alpha: 60x60 with cover, two entries (N road, W gap)
box("arena_alpha_floor","zone",-80,-70,60,60,0.2)
for i,(cx,cy) in enumerate([(-95,-85),(-65,-85),(-80,-70),(-95,-55),(-65,-55)]): box(f"arena_cover_{i}","cover",cx,cy,6,2,1.6)
box("arena_wall_w1","wall",-110,-85,2,24,5); box("arena_wall_w2","wall",-110,-55,2,16,5)  # W gap 14m? y-73..-67 -> 6m
box("arena_wall_s","wall",-80,-100,60,2,5); box("arena_wall_e","wall",-50,-70,2,56,5)
box("arena_high_ground","platform",-60,-92,14,10,3)
# mid objective compound with rooftop route
box("mid_objective","zone",0,0,40,40,0.2)
box("mid_tower","landmark",0,25,16,16,40)
box("mid_bldg_a","building",-35,28,22,18,14); box("mid_bldg_b","building",35,28,22,18,14); box("mid_bldg_c","building",35,-28,22,18,14); box("mid_bldg_d","building",-35,-28,22,18,14)
# roof_loop: catwalks at z=14 linking buildings via ramps
box("roof_walk_n","platform",0,28,48,5,14); box("roof_walk_n_top","walkway",0,28,48,5,0.4,14)
box("roof_ramp_w","ramp",-62,28,20,5,14); box("roof_ramp_e","ramp",62,28,20,5,14)
# choke_beta: 9m gap between two long buildings, alt flank via alley south
box("choke_bldg_n","building",110,18.5,50,28,16); box("choke_bldg_s","building",110,-18.5,50,28,16)
box("choke_alley_flank","zone",110,-50,50,6,0.2); box("choke_flank_roof","platform",135,0,10,10,6)
# extraction
box("extract_pad","zone",250,0,30,30,0.2); box("extract_beacon","landmark",270,0,4,4,25)
box("extract_cover_a","cover",235,12,6,2,1.6); box("extract_cover_b","cover",235,-12,6,2,1.6)
L=dict(artifact="stage0_slice_v02",stage="Stage 0",mode="greybox-only",units="m",
 playable_extents_m=dict(x_min=-300,x_max=300,y_min=-220,y_max=220,z_min=0,z_max=120),
 metrics=dict(vehicle_lane_min_width=12,choke_gap_width=9,cover_height=1.6,roof_level=14),
 routes=dict(critical_path=[["spawn",-250,0],["arena_alpha_edge",-80,-30],["mid_objective",0,0],["choke_beta",110,0],["extraction",250,0]],
             optional_loops=dict(east_loop=["road_east_n","road_east_c","road_east_s"],roof_loop=["roof_ramp_w","roof_walk_n","roof_ramp_e"])),
 encounter_zones=["arena_alpha","choke_beta"],boxes=B)
json.dump(L,open("blockout/stage0_slice_v02.layout.json","w"),indent=1)
# validator
import itertools
walls=[b for b in B if b["kind"] in("wall","building","landmark")]
def hit(b,x,y):return abs(x-b["x"])<=b["sx"]/2 and abs(y-b["y"])<=b["sy"]/2
ok=True
for i in range(-250,251,5):
    for w in walls:
        if hit(w,i,0):print("FAIL critical path blocked by",w["id"],"at x",i);ok=False
n=[b for b in B if b["id"]=="choke_bldg_n"][0];s=[b for b in B if b["id"]=="choke_bldg_s"][0]
gap=(n["y"]-n["sy"]/2)-(s["y"]+s["sy"]/2);print("choke gap",gap);ok&=gap>=9-1e-6
print("boxes",len(B),"VALID" if ok else "INVALID")
