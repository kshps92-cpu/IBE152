"""
import os

print(os.getcwd()) #cwd = current working directory(folder)

full = os.path.abspath('report.txt')

os.chdir('Oblig')

print(os.path.exists('report.txt'))
print(os.path.exists(full))

print(os.path.exists('Oblig/Test'))

print(os.path.isdir('Oblig/Test'))

print(os.path.isfile('Oblig/Sang Hoon Kim - Oblig3.py'))

print(os.path.join('IBE152-INNFØRING I PROGRAMMERING', 'Oblig', 'Test', 'Yeas.txt'))


num_days = 300
num_blonde_per_day = 4

writer = open('blonde.txt', 'w')
writer.write(str(num_days))
writer.write(str(num_blonde_per_day))
writer.close() #3004

print(open('blonde.txt').read())


line = (f'I have been smashing for {(num_days//4)} days, {num_blonde_per_day} blondes per day.')
print(line)

writer = open('blonde.txt', 'w')
writer.write(f'Number of days: {num_days}\n')
writer.write(f'Number of blondes per day: {num_blonde_per_day}\n')
writer.close()

book = open('blonde.txt').read()

print(book)

a = ['Jane', 'Sabrina']
b  ={'thicc': 2, 'slim': 3}

line2 = f'My best were {a}, and my top 5 were {b}.'

print(line2)

import yaml

config = {
    'photo_dir': 'photos',
    'data_dir' : 'photo_info',
    'extensions': ['jpg', 'jpeg'],
}

config_filename = 'config.yaml'
writer = open(config_filename, 'w')
yaml.dump(config, writer)
writer.close()

readback = open(config_filename).read()
print(readback)

reader = open(config_filename)
config_readback = yaml.safe_load(reader)
print(config_readback)

print('--------------------------------------------')

print(config['data_dir'])

os.makedirs(config['data_dir'], exist_ok=True)
db_file = os.path.join(config['data_dir'], 'captions')
print(db_file)

import shelve

db = shelve.open(db_file, 'n')
print(db)
key = 'jan-2023/photo1.jpg' 
db[key] = 'Cat nose'

print(db[key])

value = db[key]
print(value)

db[key] = 'Close up view of a cat nose'
print(db[key])

print(list(db.keys()))
print(list(db.values()))

print(key in db)

for key in db:
    print(key, ':', db[key])

db.close()

print(os.listdir(config['data_dir']))

for file in os.listdir(config['data_dir']):
    if file.startswith('captions'):
        print(file)

def sort_word(word):
    return ''.join(sorted(word))

word = 'pots'
key = sort_word(word)
print(key)

db = shelve.open('anagram_map', 'n')
db[key] = [word]
print(db[key])

word = 'tops'
key = sort_word(word)
print(key)

db[key].append(word)
print(db[key])

anagram_list = db[key]
anagram_list.append(word)
db[key] = anagram_list

print(db[key])

print('######################')

ord = 'evil'
key1 = sort_word(ord)
print(key1)


database = shelve.open('word_map', 'n')
database[key1] = [ord]
print(database[key1])

ord = 'vile'
key1 = sort_word(ord)
print(key1)

database[key1].append(ord)
print(database[key1])

anagram_list1 = database[key1]
anagram_list1.append(ord)
database[key1] = anagram_list1

print(database[key1])

print('######################')

import os

print(os.getcwd())
print(os.path.exists('photos/jan-2023/photo1.jpg'))

path1 = 'photos/jan-2023/photo1.jpg'
data1 = open(path1, 'rb').read()
print(type(data1))

path2 = 'photos/jan-2023/photo2.jpg'
data2 = open(path2, 'rb').read()
print(data1 == data2)

print(len(data1))
print(len(data2))

def same_contents(path1, path2):
    data1 = open(path1, 'rb').read()
    data2 = open(path2, 'rb').read()
    return data1 == data2

print(same_contents(path1, path2))

import hashlib

md5_hash = hashlib.md5()
type(md5_hash)
print(type(md5_hash))

md5_hash.update(data1)
digest = md5_hash.hexdigest()
print(digest)

def md5_digest(filename):
    data = open(filename, 'rb').read()
    md5_hash = hashlib.md5()
    md5_hash.update(data)
    digest = md5_hash.hexdigest()
    return digest

filename2 = 'photos/jan-2023/photo2.jpg'
print(md5_digest(filename2))

def walk(dirname):
    for name in os.listdir(dirname):
        path = os.path.join(dirname, name)
        if os.path.isfile(path):
            print(path)
        elif os.path.isdir(path):
            walk(path)

(walk('photos_123'))
"""
"""
s = '1 2\t 3\n 4'
print(s)

print(repr(s))

print(os.getcwd())

def replace_all(old, new, source_path, dest_path):
    copy_original = open(source_path)
    cofile = copy_original.read()
    copy_original.close()
    
    newtext = cofile.replace(old, new)
    writer = open(dest_path, 'w')
    writer.write(newtext)
    writer.close()

replace_all('Molly', 'Erin', 'Test/Ex 10.3.txt', 'Test1.txt') 


text = 'Molly is a baby. Molly likes milk.'

writer = open('names.txt', 'w')
writer.write(text)
writer.close()

def replace_name(source_path, dest_path):
    reader = open(source_path)
    content = reader.read()
    print(content)
    reader.close()

    new_content = content.replace('Molly', 'Eirin')

    writer = open(dest_path, 'w')
    writer.write(new_content)
    writer.close()
    return new_content


print(replace_name('names.txt', 'newnames.txt'))

text = 'Python is fun.'
new_text = 'I am learning file handling.'


writer = open('message.txt', 'w')
writer.write(text)
writer.close()

def add_message(source_path, dest_path):
    reader = open(source_path)
    content = reader.read()
    reader.close()

    new_content = content + '\n' + new_text

    writer = open(dest_path, 'w')
    writer.write(new_content)
    writer.close()
    return new_content

print(add_message('message.txt', 'new_message.txt'))


text = 'Status: unfinished'
writer = open('status.txt', 'w')
writer.write(text)
writer.close()

def mark_finished(path):
    reader = open(path)
    content = reader.read()
    reader.close()

    new_content = content.replace('unfinished', 'finished')

    writer = open(path, 'w')
    writer.write(new_content)
    writer.close()
    return new_content

print(mark_finished('status.txt'))
"""
"""
import yaml
import os
import shelve

def sort_word(word):
    return ''.join(sorted(word))

word = 'pots'
key = sort_word(word)
print(key)

db = shelve.open('anagram_map', 'n')

db[key] = [word]
print(db[key])

word = 'tops'
key = sort_word(word)
print(key)

anagram_list = db[key]
anagram_list.append(word)
db[key] = anagram_list

print(db[key])

def add_word(word, shelf_object):
    key = sort_word(word)

    if key in shelf_object:
        anagram_list = shelf_object[key]
        anagram_list.append(word)
        shelf_object[key] = anagram_list
    else: 
        shelf_object[key] = [word]
        
    return shelf_object[key]

add_word('spot', db)

print(db[key])

print(os.path.splitext(os.getcwd()))
"""
import os

extensions = ['.jpg', '.jpeg', '.png', '.gif']

def is_image(path, extensions):
    name, extension = os.path.splitext(path)
    if extension in extensions:
        return True
    else:
        return False

print(is_image("photos/molly.jpg", extensions))
print(is_image("photos/report.txt", extensions))

writer = open('text.txt', 'w')
writer.write('Molly is a baby!')
writer.close()

reader = open('text.txt', 'rb')
content = reader.read()
reader.close()
print(content)

import hashlib

md5 = hashlib.md5(content)
digest = md5.hexdigest()
print(digest)

def md5_digest(path):
    reader = open(path, 'rb')
    content = reader.read()
    reader.close()
    md5 = hashlib.md5(content)
    digest = md5.hexdigest()
    return digest

print(md5_digest('text.txt'))

import shelve

db = shelve.open('file_digests', 'n')

digest = md5_digest('text.txt')
db[digest] = ['text.txt']

if digest in db:
    paths = db[digest]
    paths.append('copy.txt')
    db[digest] = paths
else:
    db[digest] = ['copy.txt']
    
def add_path(path, shelf):
    digest = md5_digest(path)
    if digest in shelf:
        paths = shelf[digest]
        paths.append(path)
        shelf[digest] = paths
    else:
        shelf[digest] = [path]

db.close()

db = shelve.open('file_digests', 'n')

def walk_images(dirname, extensions, shelf):
    for name in os.listdir(dirname):
        path = os.path.join(dirname, name)
        if os.path.isfile(path) and is_image(path, extensions):
            add_path(path, shelf)
        elif os.path.isdir(path):
            walk_images(path, extensions, shelf)
        
            
(walk_images('Oblig', extensions, db))
print(list(db.items()))