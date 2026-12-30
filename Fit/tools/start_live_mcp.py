import bpy
import sys
import time

BLEND = r"C:/Users/TYG3R/.abacusai-bot/session-home/Zenith/Fit/V26/Interceptor.blend"

print("[MCP-LIVE] starting setup")

# Open target file so user sees current working model
try:
    bpy.ops.wm.open_mainfile(filepath=BLEND)
    print(f"[MCP-LIVE] opened {BLEND}")
except Exception as e:
    print(f"[MCP-LIVE] open_mainfile failed: {e}")

# Enable Higgsfield extension/add-on if needed
addon_keys = [
    "higgsfield_blender",
    "bl_ext.user_default.higgsfield_blender",
]
for key in addon_keys:
    try:
        bpy.ops.preferences.addon_enable(module=key)
        print(f"[MCP-LIVE] addon enabled: {key}")
    except Exception as e:
        print(f"[MCP-LIVE] addon enable skipped for {key}: {e}")

# Try to start MCP service directly
started = False
for modname in ("higgsfield_blender.mcp_service", "bl_ext.user_default.higgsfield_blender.mcp_service"):
    try:
        m = __import__(modname, fromlist=["*"])
        try:
            prefs = m.addon_preferences()
            if prefs is not None:
                prefs.mcp_enabled = True
                print("[MCP-LIVE] mcp_enabled preference set True")
        except Exception as e:
            print(f"[MCP-LIVE] could not set mcp_enabled: {e}")

        try:
            m.start_mcp_service()
            state, detail = m.status()
            print(f"[MCP-LIVE] status: {state} | {detail}")
            started = True
            break
        except Exception as e:
            print(f"[MCP-LIVE] start_mcp_service failed in {modname}: {e}")
    except Exception as e:
        print(f"[MCP-LIVE] import failed for {modname}: {e}")

if not started:
    print("[MCP-LIVE] MCP start not confirmed from script; UI may still need one-click enable in Higgsfield panel.")

print("[MCP-LIVE] setup complete")
