from roboflow import Roboflow
rf = Roboflow(api_key="Ug7oaOrxjbIg9ZKDn35B")
project = rf.workspace("noor-mtiti").project("pothole-detection-5c180")
version = project.version(1)
dataset = version.download("yolov8")
                