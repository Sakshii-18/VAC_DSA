# we still taking 6 seconds to excecute the code
# use of asyncio.gather()



import asyncio
import time

async def call_api(url):                                # couroutine
    # the moment i write async before any function, that function become coroutine. 

    print(f"calling api for image")

    # time.sleep(3)                      
    # # this time.sleep() is the culprit.
    # this is blocking the code.
    # Because when i am doing time.sleep, it is not telling asyncio that i am waiting.
    # it is supposed to tell asyncio that i am waitng.
    # so that these 3 seconds, asyncio will or eventloop will go and do something else.
    # but with time.sleep, it is not doing that.......basically, asyncio will shift control to something else.

    # so usually you will see that whenever we write asynchronius code, there will be some culprit or there will be some blocking code in between
    # that will not allow the event manager or eventloop to switch.


    # so what i am expecting time.sleep to do is that it should talk to the event manager and
    # it should tell the event manager that i am now going to wait for something.
    # and you(eventloop) are free to do something and therefore you are free to do some other work.
    # this is the information that should go to the eventloop.
    # then only this eventloop can shift from one task to another


    # so there has to be some kind of a await.
    # here we are not awaiting anything.
    
    # await time.sleep(3)
    # here we used await before time.sleep but time.sleep is not a coroutine/task/future.
    # so applying await here will not make any sense.
    # we will use asynchronus version of this time.sleep 

    await asyncio.sleep(3)
    # here we used the asynchronous version of time.sleep
    # asyncio.sleep is the coroutine
    # now when i come across this await, this will tell the event loop that i am going to sleep or awaiting for 3 seconds
    # i dont have anything to do for three seconds. you(eventloop) can go ahead and do something else.
    
    
   
    # print(type(time.sleep(3)))    #NoneType
    # print(type(time.sleep))      #builtin function
    # print(type(asyncio.sleep(3)))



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





# download_image("image-1.jpg")            
# download_image("image-2.jpg") 
# if I run this code, i cant do this download image. i cant call this function because we dont have have function anymore.
# what we have is a co-routine.
# in order to run co-routine i need another co-routine. 
# i am going to call it in the main function

async def main():   # i am going to call this is my main function and this is also a co-routine because this is also having a async here 
#                               i will put all my code in this main coroutine.
    start = time.time()
    


    # download_image("image-1.jpg")      
    # download_image("image-2.jpg")     
    # if you look at this download image now, this is a function call. if i run this code, it is not going to execute anything.


    # await download_image("image-1.jpg")                  # coroutine object
    # await download_image("image-2.jpg")                  # coroutine object
    # since this is not a function....this is co-routine
    # we have to create co-routine object.---------------------------------------------------------------
    # how do we execute it?
    # so, if you want to to execute it, we have to await it.
    # what is this async means?
    # async is the word that is allowing us to define a co-routine.
    # when i say await, after await i have to put something that is awaitable

    # there is three types of awaitable in python.
    # the first one is co-routine.
    # second one is a task.
    # third one is a future.
    # these three things come after await.
    # in this case, we are having a coroutine.


    # so, what does await really mean here?
    # await means that..we are telling the event loop that we are going to wait for this coroutine to finish.



    # await asyncio.gather(
    #     download_image("image-1.jpg"),
    #     download_image("image-2.jpg")
    # ) or 
    
    coro1 = download_image("image-1.jpg")
    coro2 = download_image("image-2.jpg")
    
    await asyncio.gather(coro1, coro2)
    # # asyncio.gather():- Multiple awaitables ko concurrently run karta hai.
    # Iska purpose hai multiple awaitables ko concurrently execute karna aur un sabke complete hone ka wait karna.



    # task1 = asyncio.create_task(
    #     download_image("image-1.jpg")
    # )

    # task2 = asyncio.create_task(
    #     download_image("image-2.jpg")
    # )

    # # await task1
    # # time.sleep(5)
    # # await asyncio.sleep(5)
    # # await task2


    

    time_taken = time.time() - start

    print(f"Total time taken {time_taken:.2f}")


# whenever we are running this main coroutine, it cannot just run on its own. 
# it has to run in the event loop. 
# there are different ways of interacting with the event loop.
# most simplest way is asyncio.run method
asyncio.run(main())
# this is how i am running the main coroutine

# end of program------------------------------------------------------------------------------------------------------------------------------------------