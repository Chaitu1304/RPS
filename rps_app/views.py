from django.shortcuts import render, redirect
import random

options = ["rock", "paper", "scissors"]

def index(request):
    return render(request, 'rps_app/index.html')


def start_game(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        rounds = int(request.POST.get('rounds'))

        request.session['username'] = username
        request.session['total_rounds'] = rounds
        request.session['current_round'] = 1
        request.session['user_score'] = 0
        request.session['computer_score'] = 0
        request.session['history'] = []  # Initialize game history list

        return redirect('result')
    return redirect('index')


def result(request):
    username = request.session.get('username', 'Player')
    total_rounds = request.session.get('total_rounds', 1)
    current_round = request.session.get('current_round', 1)
    user_score = request.session.get('user_score', 0)
    computer_score = request.session.get('computer_score', 0)
    history = request.session.get('history', [])

    outcome = None
    player_choice = None
    computer_choice = None
    final_winner = None
    game_over = False

    if request.method == 'POST':
        player_choice = request.POST['choice']
        computer_choice = random.choice(options)

        if player_choice == computer_choice:
            outcome = "It's a tie!"
        elif (player_choice == "rock" and computer_choice == "scissors") or \
             (player_choice == "paper" and computer_choice == "rock") or \
             (player_choice == "scissors" and computer_choice == "paper"):
            outcome = "You win!"
            user_score += 1
        else:
            outcome = "Computer wins!"
            computer_score += 1

        # Update scores and round
        request.session['user_score'] = user_score
        request.session['computer_score'] = computer_score
        current_round += 1
        request.session['current_round'] = current_round

        # Add round history
        history.append({
            'round': current_round - 1,
            'player_choice': player_choice,
            'computer_choice': computer_choice,
            'outcome': outcome,
        })
        request.session['history'] = history
        request.session.modified = True  # Ensure Django saves session changes

        # Check for game over
        game_over = current_round > total_rounds
        if game_over:
            if user_score > computer_score:
                final_winner = "🎉 You won the game!"
            elif computer_score > user_score:
                final_winner = "💻 Computer won the game!"
            else:
                final_winner = "🤝 It's a draw!"

    context = {
        'username': username,
        'total_rounds': total_rounds,
        'round': current_round if player_choice is None else current_round - 1,
        'user_score': user_score,
        'computer_score': computer_score,
        'outcome': outcome,
        'player_choice': player_choice,
        'computer_choice': computer_choice,
        'game_over': game_over,
        'final_winner': final_winner,
        'history': history,
    }
    return render(request, 'rps_app/result.html', context)


def reset(request):
    request.session.flush()
    return redirect('index')
