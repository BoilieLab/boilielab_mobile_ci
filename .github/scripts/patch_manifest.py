import xml.etree.ElementTree as ET

manifest_path = "android/app/src/main/AndroidManifest.xml"

# Register namespace
ET.register_namespace("android", "http://schemas.android.com/apk/res/android")

tree = ET.parse(manifest_path)
root = tree.getroot()

# Find application element
app = root.find("application")
if app is None:
    print("ERROR: <application> not found")
    sys.exit(1)

ns = "http://schemas.android.com/apk/res/android"
flutter_embedding = app.find(f".//meta-data[@android:name='flutterEmbedding']", namespaces={"android": ns})

if flutter_embedding is None:
    # Create meta-data element
    meta = ET.SubElement(app, "meta-data")
    meta.set(f"{{{ns}}}name", "flutterEmbedding")
    meta.set(f"{{{ns}}}value", "2")
    tree.write(manifest_path, encoding="utf-8", xml_declaration=True)
    print("=== Manifest patched with xml.etree ===")
else:
    print("=== flutterEmbedding already present ===")

# Verify
tree = ET.parse(manifest_path)
app = tree.getroot().find("application")
for elem in app:
    if elem.tag.endswith("meta-data") and elem.get(f"{{{ns}}}name") == "flutterEmbedding":
        print(f"Found: {elem.get(f'{{{ns}}}name')} = {elem.get(f'{{{ns}}}value')}")
        break
