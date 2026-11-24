import logging


#logging files to see how they print detailed message of what is happening in our codes

name = "brownstyl"
age = 20
school = "Learn2earn.ng"

logging.basicConfig(
    level=logging.INFO,
    filename="dashboard.txt",
    filemode= "w",
    format= "%(levelname)s -- %(message)s"
)

logging.debug("Security check mount's here")
logging.info(f"my name is {name}, i'm {age}yrs old, and schools in {school}")
logging.warning("Note that this message is not a contradicting message at all....")
logging.error("cannot access variables please check and correct the use of your variable.")