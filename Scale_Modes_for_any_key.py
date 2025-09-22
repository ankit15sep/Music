#import itertools
the_notes = ['A','Bb/A#','B','C','Db/C#','D','Eb/D#','E','F','Gb/F#','G','Ab/G#']
def major_scale(key):
##major scale formula: root, whole, whole, half, whole, whole, whole, half
    root = the_notes.index(key)
    second = root + 2
    if second > 11:
        second = second - 12
    third = second +2
    if third > 11:
        third = third - 12
    fourth = third + 1
    if fourth > 11:
        fourth = fourth - 12
    fifth = fourth + 2
    if fifth > 11:
        fifth = fifth - 12
    sixth = fifth + 2
    if sixth > 11:
        sixth = sixth - 12
    seventh = sixth+2
    if seventh > 11:
        seventh = seventh - 12
    octave = seventh + 1
    if octave > 11:
        octave = octave - 12
    Major_scale_notes = [the_notes[root], the_notes[second], the_notes[third], the_notes[fourth], the_notes[fifth], the_notes[sixth],
    the_notes[seventh], the_notes[octave]]
    return Major_scale_notes

def dorian_scale(key):
##minor scale with major 6th  
    root = the_notes.index(key)
    second = root + 2
    if second > 11:
        second = second - 12
    third = second +1
    if third > 11:
        third = third - 12
    fourth = third + 2
    if fourth > 11:
        fourth = fourth - 12
    fifth = fourth + 2
    if fifth > 11:
        fifth = fifth - 12
    sixth = fifth + 2
    if sixth > 11:
        sixth = sixth - 12
    seventh = sixth+1
    if seventh > 11:
        seventh = seventh - 12
    octave = seventh + 2
    if octave > 11:
        octave = octave - 12
    Dorian_scale_notes = [the_notes[root], the_notes[second], the_notes[third], the_notes[fourth], the_notes[fifth], the_notes[sixth],
    the_notes[seventh], the_notes[octave]]
    return Dorian_scale_notes

def phrygian_scale(key):
##minor scale with flat 2nd
    root = the_notes.index(key)
    second = root + 1
    if second > 11:
        second = second - 12
    third = second +2
    if third > 11:
        third = third - 12
    fourth = third + 2
    if fourth > 11:
        fourth = fourth - 12
    fifth = fourth + 2
    if fifth > 11:
        fifth = fifth - 12
    sixth = fifth + 1
    if sixth > 11:
        sixth = sixth - 12
    seventh = sixth+2
    if seventh > 11:
        seventh = seventh - 12
    octave = seventh + 2
    if octave > 11:
        octave = octave - 12
    Phrygian_scale_notes = [the_notes[root], the_notes[second], the_notes[third], the_notes[fourth], the_notes[fifth], the_notes[sixth],
    the_notes[seventh], the_notes[octave]]
    return Phrygian_scale_notes

def lydian_scale(key):
##major + #4
    root = the_notes.index(key)
    second = root + 2
    if second > 11:
        second = second - 12
    third = second +2
    if third > 11:
        third = third - 12
    fourth = third + 2
    if fourth > 11:
        fourth = fourth - 12
    fifth = fourth + 1
    if fifth > 11:
        fifth = fifth - 12
    sixth = fifth + 2
    if sixth > 11:
        sixth = sixth - 12
    seventh = sixth+2
    if seventh > 11:
        seventh = seventh - 12
    octave = seventh + 1
    if octave > 11:
        octave = octave - 12
    Lydian_scale_notes = [the_notes[root], the_notes[second], the_notes[third], the_notes[fourth], the_notes[fifth], the_notes[sixth],
    the_notes[seventh], the_notes[octave]]
    return Lydian_scale_notes

def mixolydian_scale(key):
#major + b7
    root = the_notes.index(key)
    second = root + 2
    if second > 11:
        second = second - 12
    third = second +2
    if third > 11:
        third = third - 12
    fourth = third + 1
    if fourth > 11:
        fourth = fourth - 12
    fifth = fourth + 2
    if fifth > 11:
        fifth = fifth - 12
    sixth = fifth + 2
    if sixth > 11:
        sixth = sixth - 12
    seventh = sixth+1
    if seventh > 11:
        seventh = seventh - 12
    octave = seventh + 2
    if octave > 11:
        octave = octave - 12
    Mixolydian_scale_notes = [the_notes[root], the_notes[second], the_notes[third], the_notes[fourth], the_notes[fifth], the_notes[sixth],
    the_notes[seventh], the_notes[octave]]
    return Mixolydian_scale_notes

def minor_scale(key):
##minor scale formula: root, whole, half, whole, whole, half, whole, whole  
    root = the_notes.index(key)
    second = root + 2
    if second > 11:
        second = second - 12
    third = second +1
    if third > 11:
        third = third - 12
    fourth = third + 2
    if fourth > 11:
        fourth = fourth - 12
    fifth = fourth + 2
    if fifth > 11:
        fifth = fifth - 12
    sixth = fifth + 1
    if sixth > 11:
        sixth = sixth - 12
    seventh = sixth+2
    if seventh > 11:
        seventh = seventh - 12
    octave = seventh + 2
    if octave > 11:
        octave = octave - 12
    Minor_scale_notes = [the_notes[root], the_notes[second], the_notes[third], the_notes[fourth], the_notes[fifth], the_notes[sixth],
    the_notes[seventh], the_notes[octave]]
    return Minor_scale_notes

def locrean_scale(key):
##minor scale + b2,b5 
    root = the_notes.index(key)
    second = root + 1
    if second > 11:
        second = second - 12
    third = second +2
    if third > 11:
        third = third - 12
    fourth = third + 2
    if fourth > 11:
        fourth = fourth - 12
    fifth = fourth + 1
    if fifth > 11:
        fifth = fifth - 12
    sixth = fifth + 2
    if sixth > 11:
        sixth = sixth - 12
    seventh = sixth+2
    if seventh > 11:
        seventh = seventh - 12
    octave = seventh + 2
    if octave > 11:
        octave = octave - 12
    Locrean_scale_notes = [the_notes[root], the_notes[second], the_notes[third], the_notes[fourth], the_notes[fifth], the_notes[sixth],
    the_notes[seventh], the_notes[octave]]
    return Locrean_scale_notes

Keywords = ["major", "dorian", "phrygian", "lydian", "mixolydian", "minor", "locrean"]
print("notes: ",the_notes)
key = input("Enter the key:")
print("Keywords: ",Keywords)
#scale = input("Oh you you want to play in "+key+", but what scale though? Give me the scale and I give you the notes: ")
#with open("Notes.txt") as f:
notes = open("notes.txt",'a')
for scale in Keywords:
    if "major" in scale:
        print("Major: "+str(major_scale(key)),file=notes)
    if "dorian" in scale:
        print("Dorian: "+str(dorian_scale(key)),file=notes)
    if "phrygian" in scale:
        print("Phrygian: "+str(phrygian_scale(key)),file=notes)
    if "lydian" in scale:
        print("Lydian: "+str(lydian_scale(key)),file=notes)
    if "mixolydian" in scale:
        print("Mixolydian: "+str(mixolydian_scale(key)),file=notes)
    if "minor" in scale:
        print("Minor: "+str(minor_scale(key)),file=notes)
    if "locrean" in scale:
        print("Locrean: "+str(locrean_scale(key)),file=notes)
notes.close()
#else:
#    print("Scale should be picked from the keyword list. Duh!")


#for scale in Keywords:
    
