def solution(bandage, health, attacks):
    time = attacks[len(attacks) - 1][0]
    print (time)
    now_health = health
    success = 0
    attack_idx = 0
    for i in range (1, time + 1):
            if i == attacks[attack_idx][0]:
                now_health -= attacks[attack_idx][1]
                if now_health <= 0:
                    return -1
                success = 0
                attack_idx +=1
            else:
                success += 1
                if success == bandage[0]:
                    success = 0
                    now_health += bandage[1] + bandage[2]
                    if now_health > health:
                        now_health = health
                else:
                    if now_health < health:
                        now_health += bandage[1]
                        if now_health > health:
                            now_health = health
                
    return now_health
                