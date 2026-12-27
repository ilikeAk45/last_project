import random
from keras.models import load_model  # TensorFlow is required for Keras to work
from PIL import Image, ImageOps  # Install pillow instead of PIL
import numpy as np


def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)
        return password

def tips():
    tips_p = ["Matikan lampu dan alat elektronik pas nggak dipakai", 
            "Ganti lampu ke LED",
            "Kurangi pemakaian AC",
            "Jalan kaki atau naik sepeda buat jarak dekat",
            "Pilih transportasi umum",
            "Kurangi makan daging merah",
            "Habisin makananmu",
            "Bawa tas belanja sendiri",
            "Pakai botol minum dan wadah makan ulang",
            "Pilah sampah dari rumah",
            "Hemat penggunaan air",
            "Tanam pohon atau tanaman di rumah"
           ]
    hasil = random.choice(tips_p)
    return hasil

def fact():
    fact_p = ["Suhu bumi terus memecahkan rekor", 
            "Kadar CO2 di atmosfer tertinggi dalam jutaan tahun",
            "Es di kutub dan gletser mencair cepat",
            "Lautan jadi lebih panas dan asam",
            "Cuaca ekstrem makin sering terjadi",
            "Es di kutub dan gletser makin cepat mencair",
            "Permukaan air laut naik lebih cepat",
            "Lautan nyerap lebih dari 90% kelebihan panas",
            "Sektor energi jadi penyumbang emisi terbesar",
            "Deforestasi memperparah pemanasan",
            "Metana jauh lebih kuat memerangkap panas daripada CO2",
            "Panas ekstrem ngebahayain kesehatan manusia"
           ]
    hasil = random.choice(fact_p)
    return hasil
def get_class(model_path, labels_path, image_path):
    np.set_printoptions(suppress=True)

    # Load the model
    model = load_model(model_path, compile=False)

    # Load the labels
    class_names = open(labels_path, "r").readlines()

    # Create the array of the right shape to feed into the keras model
    # The 'length' or number of images you can put into the array is
    # determined by the first position in the shape tuple, in this case 1
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

    # Replace this with the path to your image
    image = Image.open(image_path).convert("RGB")

    # resizing the image to be at least 224x224 and then cropping from the center
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    # turn the image into a numpy array
    image_array = np.asarray(image)

    # Normalize the image
    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

    # Load the image into the array
    data[0] = normalized_image_array

    # Predicts the model
    prediction = model.predict(data)
    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence_score = prediction[0][index]

    # Print prediction and confidence score
    print("Class:", class_name[2:], end="")
    print("Confidence Score:", confidence_score)



        

        

