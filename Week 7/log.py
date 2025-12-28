def log(severity, text):
    myfile = open('info.log', 'a')
    myfile.write(severity + ': ' + text + '\n')
    myfile.close
