def get_average_grade(scores):

    score_media = 0

    score_media = sum(scores) // len(scores)

   #print(score_media)

    match score_media:

        case 97<= score_media>=100:
            return "A+"

        case 93<= score_media>=96:
            return "A"

        case 90<= score_media>=92:
            return "A-"

        case 87<= score_media>=89:
            return "B+"

        case 80<= score_media>=82:
        case 97<= score_media>=100:
            return "A+"
            return "B"

        case 77<= score_media>=79:
            return "B-"

        case 73<= score_media>=76:
            return "C+"

        case 70<= score_media>=72:
            return "C"

        case 67<= score_media>=69:
            return "C-"

        case 97<= score_media>=100:
            return "A+"
    return scores


get_average_grade([92, 91, 90, 94, 89, 93])

"""get_average_grade([84, 89, 85, 100, 91, 88, 79])

get_average_grade([63, 69, 65, 66, 71, 64, 71, 64, 65])

get_average_grade([97, 98, 99, 100, 96, 97, 98, 99, 100])

get_average_grade([75, 100, 88, 79, 80, 78, 64, 60])

get_average_grade([45, 48, 50, 52, 100, 54, 56, 58, 59])"""

