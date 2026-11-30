import time

def call_api(url):
    print(f"calling api for image")
    time.sleep(3)
    print(f"received api response for --{url} !!!")

def download_image(name):
    print("starting download")
    call_api(f"images.com/download/{name}")
    print(f"done downloadig --{name}")

start = time.time()

download_image("image-1.jpg")
download_image("image-2.jpg")

time_taken = time.time() - start

print(f"Total time taken {time_taken:.2f}")