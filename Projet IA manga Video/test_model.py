import numpy as np
import onnxruntime as ort
from PIL import Image, ImageOps

session = ort.InferenceSession(
    "face_paint_512_v2_0.onnx",
    providers=["CPUExecutionProvider"],
)

with Image.open("photo.jpg") as photo:
    photo_carree = ImageOps.fit(photo.convert("RGB"), (512, 512))

pixels = np.asarray(photo_carree, dtype=np.float32)
pixels_normalises = pixels / 127.5 - 1.0
image_modele = pixels_normalises.transpose(2, 0, 1)[None, ...]

nom_entree = session.get_inputs()[0].name
sortie = session.run(None, {nom_entree: image_modele})[0]

portrait = sortie[0].transpose(1, 2, 0)
portrait = np.clip((portrait + 1.0) * 127.5, 0, 255).astype(np.uint8)
Image.fromarray(portrait).save("portrait_manga.png")