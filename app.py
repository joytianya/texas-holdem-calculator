from flask import Flask, render_template, request, jsonify
from poker_calculator import PokerCalculator

app = Flask(__name__)
calculator = PokerCalculator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.json
        hole_cards_str = data.get('hole_cards', [])
        community_cards_str = data.get('community_cards', [])
        num_opponents = int(data.get('num_opponents', 1))
        pot_size = float(data.get('pot_size', 0))
        call_amount = float(data.get('call_amount', 0))
        current_bet = float(data.get('current_bet', 0))
        your_chips = float(data.get('your_chips', 1000))
        position = data.get('position', 'middle')
        street = data.get('street', 'flop')

        hole_cards = [calculator.parse_card(c) for c in hole_cards_str]
        community_cards = [calculator.parse_card(c) for c in community_cards_str]

        hole_cards = [c for c in hole_cards if c]
        community_cards = [c for c in community_cards if c]

        if len(hole_cards) != 2:
            return jsonify({'error': '请输入2张手牌'}), 400

        if len(community_cards) > 5:
            return jsonify({'error': '公共牌不能超过5张'}), 400

        prob_result = calculator.calculate_win_probability(
            hole_cards, community_cards, num_opponents, num_simulations=2000
        )

        hand_strength = calculator.get_hand_strength(hole_cards, community_cards)

        action_result = calculator.recommend_action(
            prob_result['win_probability'],
            prob_result['tie_probability'],
            pot_size,
            call_amount,
            current_bet,
            your_chips,
            position,
            street
        )

        result = {
            'win_probability': prob_result['win_probability'],
            'tie_probability': prob_result['tie_probability'],
            'loss_probability': prob_result['loss_probability'],
            'hand_strength': hand_strength,
            'primary_action': action_result['primary_action'],
            'reasoning': action_result['reasoning'],
            'bet_suggestions': action_result['bet_suggestions'],
            'expected_value': action_result['ev'],
            'pot_odds_needed': action_result['pot_odds_needed'],
            'risk_level': action_result['risk_level'],
            'simulations': prob_result['simulations'],
            'method': prob_result.get('method', 'monte_carlo')
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10086, debug=True)