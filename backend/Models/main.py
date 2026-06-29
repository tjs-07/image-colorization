import numpy as np
import cv2

prototxt_path = 'C:/Users/Ram/Downloads/Models/colorization_deploy_v2.prototxt'
model_path    = 'C:/Users/Ram/Downloads/Models/colorization_release_v2.caffemodel'
kernel_path   = 'C:/Users/Ram/Downloads/Models/pts_in_hull.npy'
image_path    = 'srk.jpg'
video_path    = 'video.mp4'

net = cv2.dnn.readNetFromCaffe(prototxt_path, model_path)
points = np.load(kernel_path)
points = points.transpose().reshape(2, 313, 1, 1)
net.getLayer(net.getLayerId("class8_ab")).blobs = [points.astype(np.float32)]
net.getLayer(net.getLayerId("conv8_313_rh")).blobs = [np.full([1, 313], 2.606, dtype="float32")]

def colorize_frame(frame):
    """Colorize a single frame/image"""
    normalized = frame.astype("float32") / 255.0
    lab = cv2.cvtColor(normalized, cv2.COLOR_BGR2LAB)
    resized = cv2.resize(lab, (224, 224))
    L = cv2.split(resized)[0]
    L -= 50

    net.setInput(cv2.dnn.blobFromImage(L))
    ab = net.forward()[0, :, :, :].transpose((1, 2, 0))
    ab = cv2.resize(ab, (frame.shape[1], frame.shape[0]))

    L = cv2.split(lab)[0]
    colorized = np.concatenate((L[:, :, np.newaxis], ab), axis=2)
    colorized = cv2.cvtColor(colorized, cv2.COLOR_LAB2BGR)
    colorized = (255.0 * colorized).astype("uint8")
    return colorized


choice = input("Do you want to colorize an (i)mage or (v)ideo? ").strip().lower()

if choice == "i":
   
    bw_image = cv2.imread(image_path)
    colorized = colorize_frame(bw_image)

    cv2.imshow("BW Image", bw_image)
    cv2.imshow("Colorized Image", colorized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

elif choice == "v":
    
    cap = cv2.VideoCapture(video_path)
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter('colorized_output.avi', fourcc, 20.0,
                          (int(cap.get(3)), int(cap.get(4))))

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        colorized = colorize_frame(frame)

        cv2.imshow("BW Video", frame)
        cv2.imshow("Colorized Video", colorized)
        out.write(colorized)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()

else:
    print("❌ Invalid choice! Please type 'i' for image or 'v' for video.")
