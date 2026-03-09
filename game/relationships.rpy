# Relationship variables
# Nemesis 0-24
# Resentful 25-49
# Neutral 50-74
# Friend 75-90
# Family 90-100
default rel_vannessa = "Neutral"
default rel_marcus = "Neutral"
default rel_samuel = "Neutral"
default rel_alfred = "Neutral"
default rel_clara = "Family"
default rel_martin = "Nemesis"
default rel_cora = "Neutral"

default vannessa_val = 60
default marcus_val = 60
default samuel_val = 60
default alfred_val = 60
default clara_val = 95
default martin_val = 20
default cora_val = 60

#Decides whether to show people or not
default know_vannessa = False
default know_marcus = False
default know_samuel = False
default know_alfred = False
default know_clara = False
default know_martin = False
default know_cora = False

#Biography
default vannessa_bio = "Biography Pending"
default marcus_bio = "Biography Pending"
default samuel_bio = "Biography Pending"
default alfred_bio = "Biography Pending"
default clara_bio = "Biography Pending"
default martin_bio = "Biography Pending"
default cora_bio = "Biography Pending"

label rel_update:
    #VANNESSA
    if vannessa_val > 100:
        $ vannessa_val = 100
    if vannessa_val < 0:
        $ vannessa_val = 0
    if vannessa_val >= 0 and vannessa_val < 25:
        $ rel_vannessa = "Nemesis"
    if vannessa_val >= 25 and vannessa_val < 50:
        $ rel_vannessa = "Resentful"
    if vannessa_val >= 50 and vannessa_val < 75:
        $ rel_vannessa = "Neutral"
    if vannessa_val >= 75 and vannessa_val < 90:
        $ rel_vannessa = "Friend"
    if vannessa_val >= 90:
        $ rel_vannessa = "Family"
    #MARCUS
    if marcus_val > 100:
        $ marcus_val = 100
    if marcus_val < 0:
        $ marcus_val = 0
    if marcus_val >= 0 and marcus_val < 25:
        $ rel_marcus = "Nemesis"
    if marcus_val >= 25 and marcus_val < 50:
        $ rel_marcus = "Resentful"
    if marcus_val >= 50 and marcus_val < 75:
        $ rel_marcus = "Neutral"
    if marcus_val >= 75 and marcus_val < 90:
        $ rel_marcus = "Friend"
    if marcus_val >= 90:
        $ rel_marcus = "Family"
    #SAMUEL
    if samuel_val > 100:
        $ samuel_val = 100
    if samuel_val < 0:
        $ samuel_val = 0
    if samuel_val >= 0 and samuel_val < 25:
        $ rel_samuel = "Nemesis"
    if samuel_val >= 25 and samuel_val < 50:
        $ rel_samuel = "Resentful"
    if samuel_val >= 50 and samuel_val < 75:
        $ rel_samuel = "Neutral"
    if samuel_val >= 75 and samuel_val < 90:
        $ rel_samuel = "Friend"
    if samuel_val >= 90:
        $ rel_samuel = "Family"
    #ALFRED
    if alfred_val > 100:
        $ alfred_val = 100
    if alfred_val < 0:
        $ alfred_val = 0
    if alfred_val >= 0 and alfred_val < 25:
        $ rel_alfred = "Nemesis"
    if alfred_val >= 25 and alfred_val < 50:
        $ rel_alfred = "Resentful"
    if alfred_val >= 50 and alfred_val < 75:
        $ rel_alfred = "Neutral"
    if alfred_val >= 75 and alfred_val < 90:
        $ rel_alfred = "Friend"
    if alfred_val >= 90:
        $ rel_alfred = "Family"
    #CLARA
    if clara_val > 100:
        $ clara_val = 100
    if clara_val < 0:
        $ clara_val = 0
    if clara_val >= 0 and clara_val < 25:
        $ rel_clara = "Nemesis"
    if clara_val >= 25 and clara_val < 50:
        $ rel_clara = "Resentful"
    if clara_val >= 50 and clara_val < 75:
        $ rel_clara = "Neutral"
    if clara_val >= 75 and clara_val < 90:
        $ rel_clara = "Friend"
    if clara_val >= 90:
        $ rel_clara = "Family"
    #MARTIN
    if martin_val > 100:
        $ martin_val = 100
    if martin_val < 0:
        $ martin_val = 0
    if martin_val >= 0 and martin_val < 25:
        $ rel_martin = "Nemesis"
    if martin_val >= 25 and martin_val < 50:
        $ rel_martin = "Resentful"
    if martin_val >= 50 and martin_val < 75:
        $ rel_martin = "Neutral"
    if martin_val >= 75 and martin_val < 90:
        $ rel_martin = "Friend"
    if martin_val >= 90:
        $ rel_martin = "Family"
    #CORA
    if cora_val > 100:
        $ cora_val = 100
    if cora_val < 0:
        $ cora_val = 0
    if cora_val >= 0 and cora_val < 25:
        $ rel_cora = "Nemesis"
    if cora_val >= 25 and cora_val < 50:
        $ rel_cora = "Resentful"
    if cora_val >= 50 and cora_val < 75:
        $ rel_cora = "Neutral"
    if cora_val >= 75 and cora_val < 90:
        $ rel_cora = "Friend"
    if cora_val >= 90:
        $ rel_cora = "Family"
    return
