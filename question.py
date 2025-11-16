from app import db, Quiz, app

question1 = Quiz(
    question="Apa yang dimaksud dengan Kecerdasan Buatan (AI)?",
    option_a="Sistem yang dapat berpikir dan belajar dari data",
    option_b="Sistem yang dapat menggantikan manusia sepenuhnya",
    option_c="Sistem yang hanya digunakan dalam permainan",
    option_d="Sistem yang memerlukan banyak energi untuk bekerja",
    answer="A"
)

question2 = Quiz(
    question="Pada pengembangan AI, library Python apa yang digunakan untuk pemrosesan gambar?",
    option_a="Pandas",
    option_b="NumPy",
    option_c="Matplotlib",
    option_d="OpenCV",
    answer="D",
)

question3 = Quiz(
    question="Apa yang dimaksud dengan Unsupervised Learning?",
    option_a="Proses belajar dengan pengalaman langsung tanpa data",
    option_b="Proses di mana algoritma belajar dari data yang berlabel",
    option_c="Proses di mana algoritma belajar dari data yang tidak berlabel",
    option_d="Proses di mana algoritma bekerja tanpa model matematika",
    answer="C"
)

question4 = Quiz(
    question="Apakah Deep Learning merupakan bagian dari Machine Learning?",
    option_a="Ya, deep learning adalah subset dari machine learning",
    option_b="Tidak, deep learning adalah topik yang terpisah",
    option_c="Ya, deep learning hanya digunakan untuk video games",
    option_d="Tidak, deep learning adalah bagian dari neural network",
    answer="A"
)

question5 = Quiz(
    question="Library Python apa yang paling umum digunakan untuk Natural Language Processing (NLP)?",
    option_a="Requests",
    option_b="Scikit-learn",
    option_c="NLTK",
    option_d="Pillow",
    answer="C"
)

question6 = Quiz(
    question="Dalam konteks Visi Komputer, apa yang merupakan tujuan utama dari deteksi objek?",
    option_a="Mengubah resolusi gambar",
    option_b="Mengidentifikasi dan melokalisasi satu atau lebih objek dalam sebuah gambar",
    option_c="Mengkompresi ukuran file gambar",
    option_d="Membuat gambar menjadi hitam dan putih",
    answer="B"
)

question7 = Quiz(
    question="Algoritma apa yang paling sering digunakan dalam model *recurrent* (RNN) untuk pemrosesan data sekuensial seperti teks?",
    option_a="K-Means",
    option_b="Random Forest",
    option_c="Long Short-Term Memory (LSTM)",
    option_d="Support Vector Machine (SVM)",
    answer="C"
)

question8 = Quiz(
    question="Ketika menerapkan model AI ke dalam aplikasi Python menggunakan framework web seperti Flask atau Django, apa peran utama dari *serialization* model?",
    option_a="Melatih model di server",
    option_b="Mengubah model menjadi format yang dapat disimpan dan dimuat (misalnya, Pickle atau Joblib)",
    option_c="Menjalankan prediksi pada data yang masuk",
    option_d="Menyediakan *interface* pengguna grafis",
    answer="B"
)


with app.app_context():
    db.session.add_all([question1, question2, question3, question4])
    db.session.commit()
    print("Pertanyaan berhasil ditambahkan!")