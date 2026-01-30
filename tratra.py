def get_average_grade(scores):

    score_media = 0

    score_media = sum(scores) // len(scores)

    print(score_media)

    
    if score_media in range(97,100):
            print("A+")

            
    if score_media in range(90,92):
            print("A-")

    
    return scores


get_average_grade([92, 91, 90, 94, 89, 93])

"""get_average_grade([84, 89, 85, 100, 91, 88, 79])

get_average_grade([63, 69, 65, 66, 71, 64, 71, 64, 65])

get_average_grade([97, 98, 99, 100, 96, 97, 98, 99, 100])

get_average_grade([75, 100, 88, 79, 80, 78, 64, 60])

get_average_grade([45, 48, 50, 52, 100, 54, 56, 58, 59])"""

