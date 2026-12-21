# # Demo program 1
# import asyncio

# async def greet():
    
#     print("Hello")
#     await asyncio.sleep(4)
#     bye()
#     print("Welcome to Asyncio")
    
# async def bye():
#     print("bye")
#     await asyncio.sleep(3)
    
# # await greet()
# asyncio.run(greet())
# asyncio.run(bye())
print("hello")



# Demo program 1
import asyncio

async def greet():
   
    await asyncio.gather(bye("1"), bye("2")) #gather works as queue : fifo
    
    
    
async def bye(num):
    print(f"bye {num}")
    await asyncio.sleep(2)
    print(f"bye {num}")


    

    
# await greet()
asyncio.run(greet())
# asyncio.run(bye())