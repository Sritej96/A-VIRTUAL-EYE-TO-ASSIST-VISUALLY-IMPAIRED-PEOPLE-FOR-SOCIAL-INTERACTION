def facerecognition():
    import os
    import cv2
    import numpy as np
    from os import listdir
    from os.path import isfile, join
    from tts.announce import announcer
    import time

    data_path = 'faces/user/'

    onlyfiles = [
        f for f in listdir(data_path)
        if isfile(join(data_path, f))
    ]

    if len(onlyfiles) == 0:
        announcer("No person data is available")
        print("No training data found")
        return

    Training_Data = []
    Labels = []
    label_name = {}

    for file in onlyfiles:

        image_path = join(data_path, file)

        images = cv2.imread(
            image_path,
            cv2.IMREAD_GRAYSCALE
        )

        if images is None:
            continue

        ID = int(
            os.path.split(image_path)[-1].split('.')[1]
        )

        Training_Data.append(
            np.asarray(images, dtype=np.uint8)
        )

        label_name[ID] = os.path.split(
            image_path
        )[-1].split('.')[0]

        Labels.append(ID)

    if len(Training_Data) == 0:
        announcer("No person data is available")
        print("No valid training data found")
        return

    Labels = np.asarray(
        Labels,
        dtype=np.int32
    )

    model = cv2.face.LBPHFaceRecognizer_create()

    model.train(
        np.asarray(Training_Data),
        Labels
    )

    print("Model trained successfully")

    face_classifier = cv2.CascadeClassifier(
        "haarcascade_frontalface_default.xml"
    )

    def face_detector(img):

        gray = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2GRAY
        )

        faces = face_classifier.detectMultiScale(
            gray,
            1.1,
            4
        )

        if len(faces) == 0:
            return img, None

        for (x, y, w, h) in faces:

            cv2.rectangle(
                img,
                (x, y),
                (x + w, y + h),
                (0, 255, 255),
                2
            )

            roi = img[
                y:y + h,
                x:x + w
            ]

            roi = cv2.resize(
                roi,
                (200, 200)
            )

            return img, roi

        return img, None

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():

        announcer("Camera could not be opened")
        print("Camera could not be opened")
        return

    begin = time.time()

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Could not read camera frame")
            break

        image, face = face_detector(frame)

        if face is not None:

            try:

                face = cv2.cvtColor(
                    face,
                    cv2.COLOR_BGR2GRAY
                )

                results = model.predict(face)

                distance = results[1]

                confidence = int(
                    100 * (
                        1 -
                        distance / 400
                    )
                )

                person_id = results[0]

                print(
                    "Confidence:",
                    confidence,
                    "Distance:",
                    distance,
                    "ID:",
                    person_id
                )

                if distance < 60:

                    person_name = label_name.get(
                        person_id,
                        "Unknown Person"
                    )

                    display_string = (
                        str(confidence)
                        + "% Confident it is "
                        + person_name
                    )

                    cv2.putText(
                        image,
                        display_string,
                        (50, 80),
                        cv2.FONT_HERSHEY_COMPLEX,
                        1,
                        (255, 120, 150),
                        2
                    )

                    print(
                        person_name
                        + " is detected"
                    )

                    announcer(
                        person_name
                        + " is detected"
                    )

                    break

                else:

                    print("Unknown Person")

                    cv2.putText(
                        image,
                        "Unknown Person",
                        (50, 80),
                        cv2.FONT_HERSHEY_COMPLEX,
                        1,
                        (0, 0, 255),
                        2
                    )

                    announcer(
                        "Unknown person is detected"
                    )

                    break

            except Exception as e:

                print(
                    "Recognition error:",
                    e
                )

                cv2.putText(
                    image,
                    "Recognition Error",
                    (50, 80),
                    cv2.FONT_HERSHEY_COMPLEX,
                    1,
                    (0, 0, 255),
                    2
                )

        else:

            cv2.putText(
                image,
                "No Face Found",
                (50, 80),
                cv2.FONT_HERSHEY_COMPLEX,
                1,
                (0, 0, 255),
                2
            )

        cv2.imshow(
            "Person Recognition",
            image
        )

        if cv2.waitKey(1) == 13:
            break

        if time.time() - begin > 10:

            announcer(
                "No person found"
            )

            print("No person found")
            break

    cap.release()
    cv2.destroyAllWindows()