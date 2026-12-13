import xml.etree.ElementTree as ET
import sys

manifest_path = "android/app/src/main/AndroidManifest.xml"
print(f"=== Patching {manifest_path} ===")

try:
    tree = ET.parse(manifest_path)
    root = tree.getroot()
    print(f"Root tag: {root.tag}")
except Exception as e:
    print(f"ERROR parsing XML: {e}")
    sys.exit(1)

ns = "http://schemas.android.com/apk/res/android"
ET.register_namespace("android", ns)

# Find application
app = root.find("application")
if app is None:
    # Try with namespace
    app = root.find(f"{{{ns}}}application")
if app is None:
    print("ERROR: <application> not found")
    print(f"Root children: {[child.tag for child in root]}")
    sys.exit(1)

print(f"Found application: {app.tag}")

# Check existing
existing = app.find(f".//meta-data[@android:name='flutterEmbedding']", namespaces={"android": ns})
if existing is not None:
    print("=== flutterEmbedding already present ===")
    print(f"Value: {existing.get(f'{{{ns}}}value')}")
    sys.exit(0)

# Add meta-data
meta = ET.SubElement(app, "meta-data")
meta.set(f"{{{ns}}}name", "flutterEmbedding")
meta.set(f"{{{ns}}}value", "2")

# Write with proper formatting
ET.indent(tree, space="    ")
tree.write(manifest_path, encoding="utf-8", xml_declaration=True)
print("=== Manifest patched with xml.etree ===")

# Verify
tree2 = ET.parse(manifest_path)
app2 = tree2.getroot().find("application")
if app2 is None:
    app2 = tree2.getroot().find(f"{{{ns}}}application")
for elem in app2:
    if elem.tag.endswith("meta-data"):
        name = elem.get(f"{{{ns}}}name")
        if name == "flutterEmbedding":
            print(f"VERIFIED: {name} = {elem.get(f'{{{ns}}}value')}")
            break
