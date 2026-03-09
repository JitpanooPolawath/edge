import cv2
import numpy as np
from PIL import Image
import os 
import subprocess
from subprocess import CalledProcessError

class video_image:

    def video_to_image(path:str, 
                       fps:int=1,
                       start_frame:int=0,
                       duration:int=5):
        
        # create temp dir
        try:
            print("Creating directory")
            video_name = path.split('/')[-1]
            out_dir = video_name.split('.')[0]
            os.makedirs(f"./images/{out_dir}", exist_ok=True)
            output = f"./images/{out_dir}/{out_dir}_%d.png"

            # trim video and convert video to images
            print("Executing ffmpeg")
            fps_ex = f"fps=1/{fps}" 
            result = subprocess.run(["ffmpeg","-ss",str(start_frame),"-i", path,'-t', str(duration),
                                    "-vf",fps_ex, str(output)])
            
            # Check if execution executed
            if result.returncode != 0:
                raise CalledProcessError
            
            print("Execution completed")

        except CalledProcessError:
            print(f"Error: {CalledProcessError}")
            exit(-1)



    def images_to_video(input_dir:str, output_path:str):
        pass

# class 



if __name__ == "__main__":
    video_image.video_to_image('DSCF2124.MOV')
    