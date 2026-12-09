import discord
from discord.ext import commands
import logging 
from dotenv import load_dotenv
import os
import random

load_dotenv()
token = os.getenv('DISCORD-TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()

#must do intents in both bot page and in code
intents.message_content = True
intents.members = True 

#like the name of the bot. if it sees this at the start of the string and then a command it recognizes, it responds accordingly
bot = commands.Bot(command_prefix='!', intents = intents)

spellList = []
ruleList = []

@bot.event
async def on_ready():
    randflag = random.randint(1,3)
    #print(f'The rand number is {randflag}')    
    if randflag == 1:
        print(f'{bot.user.name} is opening its spellbook')
    elif randflag == 2:
        print(f'{bot.user.name} is preparing its spells')
    elif randflag == 3:
        print(f'{bot.user.name} is rolling its initiative')
    readToArray("./assets/spellListAlph.txt", spellList)
    readToArray("./assets/ruleListAlph.txt", ruleList)
    #print(f'{len(spellList)}') #there should be 477 objects in an unchanged spell list as of 2026-08-05


@bot.command() #this is a command, a function that can be called with the specific command specifier from the discord chat 
async def echo(ctx):#ctx stands for context
    await ctx.send(f"echo!")


#spell command
@bot.command()
async def spell(ctx, *, msg):
    #change spaces to dash since list uses dashes and replaces all front spaces 
    msgCopy = msg.strip()
    msgCopy = msgCopy.replace(' ', '-')
    msgCopy = msgCopy.lower()

    if msgCopy == "help":
        await ctx.reply(f"The \"spell\" command finds and retrieves the rules of a specified spell as a png.\nTo use this command, just write the name of the spell you are trying to find after the command.\n An example of this would look like \"!spell tasha's hideous laughter\".\n")
        return 
    image_file = None

    #binary Search
    #this connects the names to the image files, also just lets me try out some algorithms
    flag = False
    left = 0
    right = len(spellList)
    while(left < right):
        mid = (left + right)//2
        if(spellList[mid] == msgCopy):
            flag = True
            image_file = discord.File(f"./assets/orderedList/spell ({mid+1}).png")
            await ctx.reply(file=image_file)
            break
        elif(spellList[mid] < msgCopy):
            left = mid + 1
        elif(spellList[mid] > msgCopy):
            right = mid


    if flag == False:
        await ctx.reply(f"Sorry, the spell \"{msg}\" could not be found.\nCheck your spelling to make sure the spell you are looking for is spelt correctly!")


#function that reads a \n seperated txt file into an array
def readToArray(f, list):
    #open the specified file
    #read it into the list
    with open(f, 'r', encoding = 'utf-8') as file:
        for line in file:
            list.append(line.replace("\n", ""))



#this command works the same as the spell list command, but since the .txt files have names matching 
@bot.command()
async def rule(ctx, *, msg):

    msgCopy = msg.strip()
    msgCopy = msgCopy.replace(' ', '-')
    msgCopy = msgCopy.lower()

    if msgCopy == "help":
        await ctx.reply(f"The \"rule\" command finds and retrieves a specific gameplay rule in the D&D 5e Rulebook. All rules found in the \"Part 2: Playing the Game\" and \"Part 3: The Rules of Magic\" section will be described here.")      
        return

    flag = False
    for rule in ruleList:
        if(rule == msgCopy):
            flag = True
            txt_file = discord.File(f"./assets/rulesList/{msgCopy}.txt")
            await ctx.reply(file = txt_file)
            break
    
    """
    #binary Search
    flag = False
    left = 0
    right = len(ruleList)
    while(left < right):
        mid = (left + right)//2
        if(ruleList[mid] == msgCopy):
            flag = True
            txt_file = discord.File(f"./rulesList/{msgCopy}.txt")
            await ctx.reply(f"{txt_file}")
            break
        elif(ruleList[mid] < msgCopy):
            left = mid + 1
        elif(ruleList[mid] > msgCopy):
            right = mid
    """

    if flag == False:
        await ctx.reply(f"Sorry, the rule \"{msg}\" could not be found.\nCheck your spelling to make sure the rule you are looking for is spelt correctly!")   

bot.run(token, log_handler = handler, log_level=logging.DEBUG)

