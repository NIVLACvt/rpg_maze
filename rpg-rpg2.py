#!/bin/python3
import random
global save1, load1, name, loaded, write, file1, file2

name = 0
name = chr(name)

# Replace RPG starter project with this code when new instructions are live

def showInstructions():
  #print a main menu and the commands
  print('''
RPG Game
========
Commands:
  go [north, east, south or west]
  get [item]
  enter look to look around
  to end the game:
  enter quit, or enter exit
=============================
Get to the Woodworking Room
with a pencil, cacti, potion,
sword, computer, frisbee,
key, basketball, clipboard,
whiteboard, violoncello,
car, classpet,
monsterhead, and knife.
=============================
     made by
      Calvin
        &
       Ben
   ENJOY THE GAME!!!    
''')   

def showStatus():
  #print the player's current status
  print('---------------------------')
  print('You are in the ' + currentRoom)
  #print the current inventory
  print('Inventory : ' + str(inventory))
  #print an item if there is one
  if "item" in rooms[currentRoom]:
    print('You see a ' + rooms[currentRoom]['item'])
  print("---------------------------")

#an inventory, which is initially empty
inventory = []

#a dictionary linking a room to other rooms
rooms = {
#             1
            'Foyer' : { 
                  'west' : 'Office',
                  'east' : 'Kindergarten',
                  'north' : 'Hall 1',
                  'south' : 'Field',
                  'item' : 'key'
                },
#              2
            'Field' : { 
                 'north' : 'Foyer',
                 'west' : 'Parking Lot', 
                 'item' : 'frisbee'
                 
                },
#               3
              'Office' : { 
                 'east' : 'Foyer',
                 'item' : 'computer'
                },
                 #4
            'Parking Lot' : {
                 'east' : 'Field',
                 'north' : 'Foyer',
                 'item' : 'car'
                },
                # 5
            'Kindergarten' : { 
                 'west' : 'Foyer',
                 'item' : 'monster'
                },
            #   6
            'Hall 1' : { 
                'south' : 'Foyer',
                'west' : 'Teacher Lounge',
                'north' : 'Hall 2'
               },
                #7
            'Teacher Lounge' : { 
                'east' : 'Hall 1',
                'item' : 'sword'
              },
                #8
            'Hall 2' : { 
               'south' : 'Hall 1',
               'north' : 'Hall 3',
               'west' : 'First Grade'
              },
                #9
            'First Grade' : { 
               'east' : 'Hall 2',
               'item' : 'potion'
              },
              #10    
            'Hall 3' : { 
               'south' : 'Hall 2',
               'north' : 'Hall 4',
               'west' : 'Secand Grade'
              },
               #11
            'Secand Grade' : { 
               'east' : 'Hall 3',
               'item' : 'cacti'
              },
                   #12
            'Hall 4' : { 
               'south' : 'Hall 3',
               'north' : 'Hall 5',
               'west' : 'Third Grade'
              },
                  #13
            'Third Grade' : { 
               'east' : 'Hall 4',
               'item' : 'pencil'
              },
                #14
            'Hall 5' : { 
               'south' : 'Hall 4',
               'north' : 'Hall 6',
               'west' : 'Forth Grade'
              },
                #15
            'Forth Grade' : { 
               'east' : 'Hall 5',
               'item' : 'classpet'
              },
                #16
            'Hall 6' : { 
               'south' : 'Hall 5',
               'north' : 'Hall 7',
               'west' : 'Fith Grade'
              },
                #17
            'Fith Grade' : { 
               'east' : 'Hall 6',
               'item' : 'clipboard'
              },
                #18
            'Hall 7' : { 
               'south' : 'Hall 6',
               'north' : 'Hall 8',
               'west' : 'Sixth Grade'              
              },
                 #19
            'Sixth Grade' : { 
               'east' : 'Hall 7',
               'item' : 'whiteboard'
              },
                #20
            'Hall 8' : { 
               'south' : 'Hall 7',
               'east' : 'Woodworking Room',
               'north' : 'Hall 9'
              },
                  #21
            'Woodworking Room' : { 
               'west' : 'Hall 8',
               'item' : 'knife'
              },
            #22
            'Hall 9' : {
               'south' : 'Hall 8',
               'west' : 'Community Room',
               'east' : 'Music Room'
              },
                #23
            'Community Room' : {
               'east' : 'Hall 9',
               'item' : 'basketball'
              },
                 #24
            'Music Room' : {
               'west' : 'Hall 9',
               'item' : 'cello'
              },



         }

#start the player in the Foyer
currentRoom = 'Foyer'


showInstructions()

#loop forever
while True:

  showStatus()

  #get the player's next 'move'
  #.split() breaks it up into an list array
  #eg typing 'go east' would give the list:
  #['go','east']
  move = ''
  while move == '':  
    move = input('>')
    
  move = move.lower().split()

  #if they type 'go' first
  if move[0] == 'go':
    #check that they are allowed wherever they want to go
    if move[1] in rooms[currentRoom]:
      #set the current room to the new room
      currentRoom = rooms[currentRoom][move[1]]
    #there is no door (link) to the new room
    else:
        print('You can\'t go that way!')

  #if they type 'get' first
  if move[0] == 'get' :
    #if the room contains an item, and the item is the one they want to get
    if "item" in rooms[currentRoom] and move[1] in rooms[currentRoom]['item']:
      #add the item to their inventory
      inventory += [move[1]]
      #display a helpful message
      print(move[1] + ' got!')
      #delete the item from the room
      del rooms[currentRoom]['item']
    #otherwise, if the item isn't there to get
    else:
      #tell them they can't get it
      print('Can\'t get ' + move[1] + '!')

  if  move[0] == 'look':
    if 'north' in rooms[currentRoom]:
      print(rooms[currentRoom]['north']+' is to the north')
    if 'east' in rooms[currentRoom]:
      print(rooms[currentRoom]['east']+' is to the east')
    if 'west' in rooms[currentRoom]:
      print(rooms[currentRoom]['west']+' is to the west')
    if 'south' in rooms[currentRoom]:
      print(rooms[currentRoom]['south']+' is to the south')
      
  if move[0] == 'quit' or move[0] == 'exit':
    break

#  if move[0] == 'nivlac':
#    print('YOU WIN THE GAME!!! and you found the cheet!!!'),
#    break
    
    

  # player loses if they enter a room with a monster
  if 'item' in rooms[currentRoom] and 'monster' in rooms[currentRoom] ['item']:
    if 'sword' in inventory:
      #delete the item from the room
      del rooms[currentRoom]['item']
      print('there is a monster... but you slay the monster!!!')
      inventory.append("monsterhead")
    else:
      print('A monster has got you... GAME OVER!!')
      break
  
  if currentRoom == 'Woodworking Room' and 'monsterhead' in inventory and 'car' in inventory and 'key' in inventory and 'basketball' in inventory and 'cello' in inventory and 'pencil' in inventory and 'cacti' in inventory and 'sword' in inventory and 'computer' in inventory and 'frisbee' in inventory and 'classpet' in inventory and 'clipboard' in inventory and 'whiteboard' in inventory and 'knife' in inventory:
    print('you did everything you needed to do... YOU WIN!!!')
    break

  #if rooms[currentRoom] == 'Hall 1' and 'key' in inventory:
  #print('test!!!')
  #  break
