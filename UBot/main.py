from logging import error
from pyrogram import Client, filters, enums
#, User, Message, filters, InlineKeyboardMarkup, InlineKeyboardButton, ChatPhoto, Photo
import pyrogram
from datetime import datetime
import os, time
from Moduli import alfabeto3, alfabeto5

api_id = 0 # insert yours 
api_hash = "0" #insert yours
app = Client("my_account", api_id, api_hash)
princ = 0 #insert your account id

app.start()
me=app.get_me()
app.stop()

# mess = string u want to take a word from
# i = starting index of the word u want
# car = end character of the word
# return the word and the ending index of the word
def parola(i, mess, car):
    p=''
    while i<len(mess) and mess[i]!=car:
        p+=mess[i]
        i+=1
    
    return p, i

# takes a message mess and an index n and returns 
# the corrisponding number which has mess[n] as first cipher
# It also returns the ending index of the number
def volte (mess, n):
    v=int(mess[n])
    n+=1
    while mess[n]!=' ':
        v*=10
        v+=int(mess[n])
        n+=1
    return v, n
 
def aggiungi (message, chatid):
        
    #persone nel gruppo
    nelGruppo=[]
    for member in app.iter_chat_members(chatid):
        nelGruppo.append(member.user.id)
        
    #metti id in lista
    msgR=message.reply_to_message.text
    print(msgR)
    i=-1    
    membri=[]
    while len(msgR)>1:        
        msgR=msgR[i+1:]
        currentID=""
        i=0
        if len(msgR)<=10:
            currentID=msgR
            msgR=""
        else:
            while msgR[i]!=' ':
                print(msgR+'\n')
                currentID+=msgR[i]
                i+=1
        membri.append(int(currentID))
            
    print(membri)   
        
    #adda
    i=0 
    j=0
    while i<len(membri):
        if membri[i] not in nelGruppo:
            if j==10:
                time.sleep(3)
                j=0
            try:
                app.add_chat_members(chatid, membri[i])
                print("aggiungo", (membri[i]))
                j+=1
            except Exception:
                print("non posso aggiungere ", membri[i])
        else:
            print((membri[i]), "è già nel gruppo")
        i+=1
        
    return

def invia(foto, msg, un):
    try:
    # try:
        app.send_photo(un, str(foto[0].file_id), foto[0].file_ref, caption=msg)
    #except :
    except IndexError:
    #try:
        app.send_message(un, msg)
    #except :
      
@app.on_message(filters.text)
def comandi(client, message):

    cmd=message.text
    chatid=message.chat.id
    
    if cmd=='.ciao':
        app.send_message(chatid, 'ciaoo')
    
    if cmd==".chatid" and (message.chat.type=="channel" or message.from_user.id==me.id or message.from_user.id==princ):
        message.delete()
        app.send_message("me", chatid)
        print(chatid)
    
    if cmd.startswith('.ripeti') and (message.from_user.id==me.id or message.from_user.id==princ):
        r, n = volte(cmd, 8)
               
        msg=cmd[n+1:]
        l=len(msg)
        
        n=0
        while n<l:
            if msg[n]==' ':
                c=n
            n+=1
        if msg[l-1]==' ':
            msg=msg[0:c]
            
        i=1
        if message.from_user.id==me.id:
            app.edit_message_text(chatid, message.message_id, msg)
        else:
            message=app.send_message(chatid, msg)
        attuale=msg
        while i<r:
            print(i)
            time.sleep(1)
            app.edit_message_text(chatid, message.message_id, attuale+'\n'+msg)
            attuale+='\n'+msg
            i+=1
    
    if cmd.startswith('.spam') and (message.from_user.id==me.id or message.from_user.id==princ):
        r, n = volte(cmd, 6)
               
        msg=cmd[n+1:]
        message.delete()
        i=1
        app.send_message(chatid, msg)
        while i<r:
            print(i)
            time.sleep(1)
            app.send_message(chatid, msg)
            i+=1

    if cmd=='.membri' and (message.from_user.id==me.id or message.from_user.id==princ):
        if message.from_user.id==me.id:
            message.delete()
            app.send_message("me", "Membri più attivi di "+message.chat.title)
        else:
            app.send_message(princ, "Membri più attivi di "+message.chat.title)
        txt=""
        i=0
        j=0
        
        for member in app.get_chat_members(chatid, filter=enums.ChatMembersFilter.RECENT): # add filter=enums.ChatMembersFilter.RECENT if u want recently active members
            if member.user.status==enums.UserStatus.ONLINE or member.user.status==enums.UserStatus.RECENTLY:
                txt+=str(member.user.id)+" "
                i+=1
                j+=1
            if i==100:
                if message.from_user.id==me.id:   
                    app.send_message("me", txt)   
                else:
                    app.send_message(princ, txt)
                txt="\n"
                i=0
        
        
        if message.from_user.id==me.id:   
            app.send_message("me", txt) 
            app.send_message("me", str(j)+" id copiati da "+message.chat.title+" ("+str(message.chat.id)+")")            
        else:
            app.send_message(princ, txt)
            app.send_message(princ, str(j)+" id copiati da "+message.chat.title) 
       
    if cmd.startswith('.aggiungi') and (message.chat.type=="channel" or message.from_user.id==me.id or message.from_user.id==princ):
        message.delete()
        if len(cmd)>9:
            if cmd[10]=="@":
                ideChat=cmd[11:]
            else:
                ideChat=int(cmd[10:])
        else:
            ideChat=chatid
            
        if app.get_chat_member(ideChat, me.id).status=="creator" or app.get_chat_member(ideChat, me.id).status=="administrator":   
            aggiungi(message, ideChat)
        else:
            app.send_message("me", "Devi avere il permesso di aggiungere membri (meglio se l'ubot è admin)")
  
    if cmd.startswith(".info") and (message.from_user.id==me.id or message.from_user.id==princ):
        try:
            message.delete()
        except PermissionError:
            pass
        
        msgR=''
        i=6

        if len(cmd)>7 and cmd[6]=='@':
            p, i=parola(7, cmd, ' ')
            persona=app.get_users(p)
            i+=1
        elif message.chat.type=='private':
            persona=app.get_users(message.chat.id)
        else:
            persona=message.reply_to_message.from_user
            
        nome=persona.first_name
        cognome=persona.last_name
        ide=persona.id
        username=persona.username
        dc_id=persona.dc_id
        numero=persona.phone_number
        try: 
            foto=app.get_profile_photos(ide)
        except AttributeError:
            pass
        
        if message.chat.type!="private" or message.chat.type!="bot":
            msgR+="Utente: \n"
        
        msgR+="ID: " + "<code>"+str(ide)+"</code>"
            
        if nome!=None:
            msgR+="\n" + "NOME: " + nome
            
        if cognome!=None:
            msgR+="\n" + "COGNOME: " + cognome
            
        if username!=None:
            msgR+="\n" + "USERNAME: @" + username
            
        if numero!=None:
            msgR+="\n" + "NUMERO: " + numero
            
        msgR+="\n" + "DC ID: " + str(dc_id) 
        
        

        if (message.chat.type=="group" or message.chat.type=="supergroup") and (len(cmd)<6 or cmd[6]!='@'):
            try:
                persona2=app.get_chat_member(chatid, ide)
                msgR+="\n\nChat: \nNome gruppo: "+message.chat.title
                
                dataIngresso=persona2.joined_date
                invitataDa=persona2.invited_by
                
                if dataIngresso!=None:
                    msgR+="\nIngresso: " + datetime.utcfromtimestamp(dataIngresso).strftime('%d/%m/%Y - %H:%M:%S')
                
                if invitataDa!=None:
                    msgR+="\nInvitata da: "
                    if invitataDa.first_name!=None:
                        msgR+=invitataDa.first_name
                
                    if invitataDa.last_name!=None:
                        msgR+=" "+invitataDa.last_name
                                            
                    if invitataDa.username!=None:
                        msgR+="( @"+invitataDa.username+" )"                        
            except Exception:
                msgR+="\n\nL'account è uscito dal gruppo."  
        if len(cmd)<=i:           
            if message.from_user.id==me.id:   
                invia(foto, msgR, "me")   
            else:
                invia(foto, msgR, princ)   
        else:
            if cmd[i:]=='chat':
                invia(foto, msgR, chatid)
            else:
                invia(foto, msgR, cmd[i:])
    
    if cmd.startswith(".shout") and (message.chat.type=="channel" or message.from_user.id==me.id or message.from_user.id==princ):
        msg=cmd[7:]
        txt="<code>"     
        i=len(msg)
        j=0
        while j<i:
            txt+=msg[j]+'   '
            j+=1
        txt+="</code>\n"  
        
        cont=1
        while cont<i:      
            txt+="<code>"+('   '*(cont+1))+"</code>\n"
            txt+="<code>"+msg[cont]+('   '*cont)+(' '*(cont-1))+msg[cont]+"</code>\n"           
            cont+=1
        
        if message.from_user.id==princ:
            app.send_message(chatid, txt)
        else:
            app.edit_message_text(chatid, message.message_id, txt)
    
    if cmd.startswith('.kill'):      
        p1, i = parola(6, cmd, '-')
        p2=cmd[i+1:]
        
        txt=". "+p1+"\n.  😡\n. く|)へ \n.  〉\n━━━━━┓ ＼＼\n┓┓┓┓┓┃  "+p2+"\n┓┓┓┓┓┃ ヽ😵ノ\n┓┓┓┓┓┃   /\n┓┓┓┓┓┃ ノ)\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃\n┓┓┓┓┓┃"
        if message.from_user.id==me.id:
            app.edit_message_text(chatid, message.message_id, txt)
        else:
            app.send_message(chatid, txt)
    
    if cmd.startswith('.ultrabig'):
        car=cmd[10]
        txt=''
        msg=''
        txt=cmd[12:]

        i=0
        while i<len(txt):
            msg+='\n\n' + alfabeto5.biglettera(txt[i], car)
            i+=1
        msg+='\n⁢ ⁢'
        if message.from_user.id!=me.id:
            app.send_message(chatid, msg)
        else:
            app.edit_message_text(chatid, message.message_id, msg)

    if cmd.startswith('.big'):
        car=cmd[5]
        txt=''
        i=7
        while i<len(cmd) and cmd[i]!=' ' and i<12:
            txt+=cmd[i]
            i+=1
        #msg=alfabeto3.riga1(txt, car)+alfabeto.riga2(txt, car)+alfabeto.riga3(txt, car)+alfabeto.riga4(txt, car)+alfabeto.riga5(txt, car)
        
        if message.from_user.id==me.id:
            app.send_message(chatid, msg)
        else:
            app.edit_message_text(chatid, message.message_id, msg)  

app.run()
