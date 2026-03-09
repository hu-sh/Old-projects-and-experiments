def biglettera (let, c):
     big=''
     blank='⁢ ⁢ '
     car=c+' '
     if let=='a' or let=='A':
          big+='<code>' + blank + 3*car + '</code>\n'
          big+='<code>' + car + 3*blank + car + '</code>\n'
          big+='<code>' + car + 3*blank + car + '</code>\n'
          big+='<code>' + 5*car + '</code>\n'
          big+='<code>' + car + 3*blank + car + '</code>\n'
          big+='<code>' + car +3*blank + car + '</code>\n'
          big+='<code>' + car + 3*blank + car + '</code>\n'
          big+='<code>' + car + 3*blank + car + '</code>'
     elif let=='b' or let=='B':
          big+='<code>' + 4*car +'</code>\n'
          big+='<code>' + car + 3*blank + car +'</code>\n'
          big+='<code>' + car + 3*blank + car +'</code>\n'
          big+='<code>' + car + 2*blank + car + '</code>\n'
          big+='<code>' + car + 3*blank + car +'</code>\n'
          big+='<code>' + car + 3*blank + car +'</code>\n'
          big+='<code>' + car + 3*blank + car +'</code>\n'
          big+='<code>' + 4*car + '</code>'
     elif let=='c' or let=='C':
          big+='<code>' + 5*car +'</code>\n'
          big+='<code>' + car +'</code>\n'
          big+='<code>' + car +'</code>\n'
          big+='<code>' + car +'</code>\n'
          big+='<code>' + car +'</code>\n'
          big+='<code>' + car +'</code>\n'
          big+='<code>' + car +'</code>\n'
          big+='<code>' + 5*car +'</code>'
     
     return big