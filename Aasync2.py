# But, in this way that this 3 seconds we are waiting, we could utilize that waiting time to start downloading image two and so on.
# both image 1 and image 2 both could have been in the downloading phase at the same time.
# we did not have to wait for image 1 to finish and then start image 2.
# so this is where our concept of concurrency is going to come into picture.

#A coroutine is a special function that can pause its execution mid-way, let other code run while it waits, and resume from the exact same spot later.

# start of program---------------------------------------------------------------------------------------------------------------------------------------

import asyncio
import time

async def call_api(url):                                # couroutine
    # the moment i write async before any function, that function become coroutine. 
    print(f"calling api for image")
    time.sleep(3)
    print(f"received api response for --{url} !!!")

async def download_image(name):                         # coroutine
    print("starting download")
    await call_api(f"images.com/download/{name}")
    print(f"done downloadig --{name}")

# we will need some kind of manager or some kind of third party entity which will keep track of this download image 1 and image 2
# Scheduler/Eventloop
# Eventloop:- this is the main concept or heart of the asyncio. 
# this eventloop is doing all the work. 
# this eventloop is going to manage these things and execute them one by one.





download_image("image-1.jpg")            
download_image("image-2.jpg") 
# # if I run this code, i cant do this download image. i cant call this function because we dont have have function anymore.
# # what we have is a co-routine.
# # in order to run co-routine i need another co-routine. 
# # i am going to call it in the main function

async def main():   # i am going to call this is my main function and this is also a co-routine because this is also having a async here 
#                               i will put all my code in this main coroutine.
    start = time.time()


    download_image("image-1.jpg")      
    download_image("image-2.jpg")     
#     # if you look at this download image now, this is a function call. if i run this code, it is not going to execute anything.


    await download_image("image-1.jpg")                  # coroutine object
    await download_image("image-2.jpg")                  # coroutine object
#     # since this is not a function....this is co-routine
#     # we have to create co-routine object.---------------------------------------------------------------
#     # how do we execute it?
#     # so, if you want to to execute it, we have to await it.
#     # what is this async means?
#     # async is the word that is allowing us to define a co-routine.
#     # when i say await, after await i have to put something that is awaitable

#     # there is three types of awaitable in python.
#     # the first one is co-routine.
#     # second one is a task.
#     # third one is a future.
#     # these three things come after await.
#     # in this case, we are having a coroutine.


#     # so, what does await really mean here?
#     # await means that..we are telling the event loop that we are going to wait for this coroutine to finish.




    coro3 = download_image("image-3.jpg")                  # coroutine object
    print(f"here {type(coro3)}")

    print(f"here {type(await coro3)}")

    print(type(download_image))



    time_taken = time.time() - start

    print(f"Total time taken {time_taken:.2f}")


# # whenever we are running this main coroutine, it cannot just run on its own. 
# # it has to run in the event loop. 
# # there are different ways of interacting with the event loop.
# # most simplest way is asyncio.run method
asyncio.run(main())
# # this is how i am running the main coroutine


# end of program --------------------------------------------------------------------------------------------------------------------------------