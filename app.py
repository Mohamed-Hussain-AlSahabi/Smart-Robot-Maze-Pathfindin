import time
import streamlit as st
from algorithms import ALGORITHMS
from problem import maze as DEFAULT_GRID, start as START, goal as GOAL, calculate_path_cost as path_cost, get_cost as cell_cost

st.set_page_config(page_title="Robot Maze Explorer", page_icon="🤖", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'Nunito',sans-serif;}
.stApp {background:#f4f6f8;color:#202a35;}
.block-container {max-width:1450px;padding-top:1.4rem;padding-bottom:2rem;}
header[data-testid="stHeader"] {background:transparent;}
h1,h2,h3 {color:#202a35;}
.hero {background:linear-gradient(115deg,#172b3d,#29485b);color:#fff;
       padding:20px 24px;border-radius:18px;margin-bottom:18px;
       box-shadow:0 8px 24px #20354820;}
.hero h1 {color:white;font-size:29px;margin:0;font-weight:800;}
.hero p {color:#d6e2e9;margin:5px 0 0;font-size:14px;}
.panel {background:#fff;border:1px solid #e5e9ed;border-radius:16px;
        padding:16px 18px;box-shadow:0 5px 18px #25384a0b;margin-bottom:14px;}
.maze-shell {background:#263746;padding:15px;border-radius:16px;
             box-shadow:inset 0 0 0 2px #435665,0 9px 22px #172b3d24;
             overflow-x:auto;}
.maze {display:grid;grid-template-columns:repeat(21,minmax(22px,1fr));
       gap:3px;min-width:520px;}
.tile {aspect-ratio:1/1;min-height:22px;border-radius:5px;position:relative;
       display:flex;align-items:center;justify-content:center;box-sizing:border-box;}
.floor {background:linear-gradient(145deg,#e7e3d9,#d8d4ca);
        border:1px solid #c7c2b7;box-shadow:inset 0 1px 2px #fff9;}
.wall {background:linear-gradient(135deg,#82909a,#586875);
       border:1px solid #46545f;box-shadow:inset 2px 2px 3px #ffffff30,
       inset -2px -2px 3px #25333d55;}
.wall:after {content:'';position:absolute;inset:3px;border-top:1px solid #ffffff30;
             border-bottom:1px solid #25333d33;border-radius:2px;}
.rough {background:repeating-linear-gradient(135deg,#c49a58,#c49a58 5px,#b88b49 5px,#b88b49 10px);
        border:1px solid #916b37;color:#fff;font-size:10px;font-weight:800;}
.explored {background:#8fc7d5;border:1px solid #5ca4b6;}
.route {background:#a8d8a9;border:1px solid #64ad70;}
.robot {background:#fff;border:2px solid #f0a52b;z-index:2;
        box-shadow:0 0 0 3px #f0a52b35,0 3px 8px #172b3d55;
        font-size:clamp(12px,1.5vw,21px);}
.start {background:#c6e7cf;border:1px solid #63a978;}
.goal {background:#f2c5d1;border:2px solid #d75a78;color:#9c2946;font-weight:900;}
.marker {font-size:clamp(10px,1.2vw,16px);line-height:1;}
.legend {display:flex;gap:13px;flex-wrap:wrap;margin-top:12px;color:#52616d;font-size:12px;}
.legend-item {display:flex;align-items:center;gap:6px;}
.swatch {width:13px;height:13px;border-radius:3px;display:inline-block;border:1px solid #0002;}
div[data-testid="stMetric"] {background:#fff;border:1px solid #e5e9ed;border-radius:13px;
    padding:12px 14px;box-shadow:0 3px 12px #2035480a;}
div[data-testid="stMetricLabel"] {color:#687783;}
div[data-testid="stMetricValue"] {color:#203548;}
div.stButton>button {border-radius:10px;font-weight:800;min-height:42px;}
div.stButton>button[kind="primary"] {background:#e56b4e;border-color:#e56b4e;}
.small-note {color:#72808b;font-size:12px;}
</style>
""", unsafe_allow_html=True)

if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "last_algorithm" not in st.session_state:
    st.session_state.last_algorithm = "BFS"

def render_maze(grid, robot_pos=None, explored=None, path=None, reveal_count=None):
    explored = explored or []
    path = path or []
    explored_set = set(explored[:reveal_count] if reveal_count is not None else explored)
    path_set = set(path)
    cells = []
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            pos = (r, c)
            classes, content = "floor", ""
            if value == 1:
                classes, content = "wall", ""
            elif value == 2:
                classes, content = "rough", "×2"
            if pos in explored_set and value != 1:
                classes, content = "explored", ""
            if pos in path_set and pos not in (START, GOAL) and pos != robot_pos:
                classes, content = "route", ""
            if pos == START and pos != robot_pos:
                classes, content = "start", "S"
            if pos == GOAL:
                classes, content = "goal", "⚑"
            if pos == robot_pos:
                classes, content = "robot", "🤖"
            cells.append(f'<div class="tile {classes}"><span class="marker">{content}</span></div>')
    return '<div class="maze-shell"><div class="maze">' + "".join(cells) + '</div></div>'

st.markdown("""
<div class="hero">
  <h1>🤖 Robot Maze Explorer</h1>
  <p>A small autonomous robot exploring corridors, walls, dead ends and obstacles</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🎮 Robot controls")
    algorithm_name = st.selectbox("Search algorithm", list(ALGORITHMS.keys()), index=0)
    speed = st.slider("Robot speed", 0.05, 0.8, 0.22, 0.05)
    st.caption("Move the slider left for faster movement.")
    run_button = st.button("▶ Start robot", type="primary", use_container_width=True)
    reset_button = st.button("↻ Reset", use_container_width=True)
    st.divider()
    st.markdown("**Maze guide**")
    st.markdown("🧱 Wall · 🟫 Rough floor (cost ×2)  \n🤖 Robot · 🟢 Route · 🏁 Exit")
    st.markdown('<p class="small-note">The robot cannot pass through walls. It must follow open corridors.</p>',
                unsafe_allow_html=True)

if reset_button:
    st.session_state.last_result = None
    st.rerun()

stats_col, maze_col = st.columns([0.78, 2.22], gap="large")
with stats_col:
    st.markdown('<div class="panel"><h3>📊 Live readings</h3></div>', unsafe_allow_html=True)
    steps_slot = st.empty()
    cost_slot = st.empty()
    explored_slot = st.empty()
    status_slot = st.empty()
    st.markdown('<div class="panel"><b>Selected algorithm</b></div>', unsafe_allow_html=True)
    st.info(algorithm_name)
with maze_col:
    st.markdown('<div class="panel"><h3>🧭 Maze view</h3><p class="small-note">Top-down view • Grey blocks are solid walls • Beige tiles are walkable floor</p></div>',
                unsafe_allow_html=True)
    maze_slot = st.empty()
    st.markdown("""
    <div class="legend">
      <span class="legend-item"><i class="swatch" style="background:linear-gradient(135deg,#82909a,#586875)"></i>Wall</span>
      <span class="legend-item"><i class="swatch" style="background:#e1ddd3"></i>Floor</span>
      <span class="legend-item"><i class="swatch" style="background:#c49a58"></i>Rough ×2</span>
      <span class="legend-item"><i class="swatch" style="background:#8fc7d5"></i>Explored</span>
      <span class="legend-item"><i class="swatch" style="background:#a8d8a9"></i>Final route</span>
    </div>
    """, unsafe_allow_html=True)

maze_slot.markdown(render_maze(DEFAULT_GRID, START), unsafe_allow_html=True)
steps_slot.metric("Steps", 0)
cost_slot.metric("Path cost", 0)
explored_slot.metric("Explored cells", 0)
status_slot.info("Ready. Choose an algorithm and start the robot.")

if run_button:
    search = ALGORITHMS[algorithm_name]
    result = search(DEFAULT_GRID, START, GOAL)
    path, explored = result["path"], result["explored"]

    if not result["found"]:
        status_slot.error("No route found. Reset and try another algorithm.")
    else:
        status_slot.info("Scanning the maze…")
        # First reveal the search frontier/explored cells, one at a time.
        for i, pos in enumerate(explored, start=1):
            maze_slot.markdown(render_maze(DEFAULT_GRID, pos, explored, [], i),
                               unsafe_allow_html=True)
            explored_slot.metric("Explored cells", i)
            time.sleep(speed / 2)

        # Then animate the robot along the returned solution path.
        running_cost = 0
        for i, pos in enumerate(path):
            if i:
                running_cost += cell_cost(DEFAULT_GRID, pos)
            maze_slot.markdown(render_maze(DEFAULT_GRID, pos, explored, path),
                               unsafe_allow_html=True)
            steps_slot.metric("Steps", i)
            cost_slot.metric("Path cost", running_cost)
            explored_slot.metric("Explored cells", len(explored))
            status_slot.info(f"Robot travelling through the maze: {i}/{len(path)-1}")
            time.sleep(speed)

        status_slot.success("🏁 The robot reached the exit!")
        st.markdown("### 🏆 Mission result")
        r1, r2, r3, r4 = st.columns(4)
        r1.metric("Algorithm", algorithm_name)
        r2.metric("Steps taken", len(path) - 1)
        r3.metric("Total cost", path_cost(DEFAULT_GRID, path))
        r4.metric("Explored cells", len(explored))
        st.caption("Normal floor costs 1. Rough floor costs 2. The starting tile is free.")

        st.session_state.last_result = result
        st.session_state.last_algorithm = algorithm_name

elif st.session_state.last_result:
    result = st.session_state.last_result
    path = result["path"]
    maze_slot.markdown(render_maze(DEFAULT_GRID, GOAL, result["explored"], path),
                       unsafe_allow_html=True)
    steps_slot.metric("Steps", len(path) - 1)
    cost_slot.metric("Path cost", path_cost(DEFAULT_GRID, path))
    explored_slot.metric("Explored cells", len(result["explored"]))
    status_slot.success("🏁 Last mission completed.")
