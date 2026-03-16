def coach_comment(score):

    if score is None:
        return "..."

    if score > 300:
        return "ممتاز! أنت متقدم."
    elif score > 100:
        return "أفضلية بسيطة."
    elif score < -300:
        return "الوضع صعب. حاول الدفاع."
    else:
        return "الوضع متوازن."