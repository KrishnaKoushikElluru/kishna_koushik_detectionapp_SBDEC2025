import torch

MODEL_PATH = r"C:/Users/koush/Downloads/ai_app/ai_app/best.pt"

print("\n📌 Loading model...")
ckpt = torch.load(MODEL_PATH, map_location="cpu")

print("\n==============================")
print("🔍 ULTRALYTICS VERSION CHECK")
print("==============================\n")

# 1️⃣ Check for version inside 'train_args'
args = ckpt.get("train_args", {})

if args:
    print("Found train_args:")
    for k, v in args.items():
        print(f"  {k}: {v}")
else:
    print("❌ No train_args found in checkpoint.")

# 2️⃣ Check for version stored in metadata
meta = ckpt.get("meta", {})

if meta:
    print("\nFound 'meta':")
    for k, v in meta.items():
        print(f"  {k}: {v}")
else:
    print("\n❌ No 'meta' section found.")

# 3️⃣ Print YOLO architecture layers (tells us exact version family)
print("\n==============================")
print("🧱 MODEL ARCHITECTURE")
print("==============================\n")

if "model" in ckpt:
    print(ckpt["model"])
else:
    print("❌ No 'model' object found in checkpoint.")

print("\n🎯 Copy ALL this output and send it to me.")
