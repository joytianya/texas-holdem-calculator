from itertools import combinations
from collections import Counter

class Card:
    SUITS = ['♠', '♥', '♦', '♣']
    RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    RANK_VALUES = {r: i for i, r in enumerate(RANKS, 2)}

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        self.value = self.RANK_VALUES[rank]

    def __repr__(self):
        return f"{self.rank}{self.suit}"

    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit

    def __hash__(self):
        return hash((self.rank, self.suit))

class PokerCalculator:
    def __init__(self):
        self.deck = [Card(rank, suit) for suit in Card.SUITS for rank in Card.RANKS]

    def parse_card(self, card_str):
        if len(card_str) < 2:
            return None
        suit = card_str[-1]
        rank = card_str[:-1]
        if suit in Card.SUITS and rank in Card.RANKS:
            return Card(rank, suit)
        return None

    def evaluate_hand(self, cards):
        if len(cards) < 5:
            return (0, [])

        best_hand = (0, [])
        for hand in combinations(cards, 5):
            rank = self._rank_hand(list(hand))
            if rank > best_hand:
                best_hand = rank
        return best_hand

    def _rank_hand(self, cards):
        ranks = sorted([c.value for c in cards], reverse=True)
        suits = [c.suit for c in cards]
        rank_counts = Counter(ranks)
        counts = sorted(rank_counts.values(), reverse=True)

        is_flush = len(set(suits)) == 1
        is_straight = (ranks == list(range(ranks[0], ranks[0]-5, -1)) or
                      ranks == [14, 5, 4, 3, 2])

        if is_straight and ranks == [14, 5, 4, 3, 2]:
            ranks = [5, 4, 3, 2, 1]

        unique_ranks = sorted(rank_counts.keys(), key=lambda x: (rank_counts[x], x), reverse=True)

        if is_straight and is_flush:
            return (8, ranks)
        if counts == [4, 1]:
            return (7, unique_ranks)
        if counts == [3, 2]:
            return (6, unique_ranks)
        if is_flush:
            return (5, ranks)
        if is_straight:
            return (4, ranks)
        if counts == [3, 1, 1]:
            return (3, unique_ranks)
        if counts == [2, 2, 1]:
            return (2, unique_ranks)
        if counts == [2, 1, 1, 1]:
            return (1, unique_ranks)
        return (0, ranks)

    def calculate_win_probability(self, hole_cards, community_cards, num_opponents=1, num_simulations=1000):
        used_cards = set(hole_cards + community_cards)
        remaining_deck = [c for c in self.deck if c not in used_cards]

        cards_needed = 5 - len(community_cards)

        if num_opponents == 1 and cards_needed <= 2:
            return self._calculate_exact_probability(hole_cards, community_cards, remaining_deck, cards_needed)
        else:
            num_simulations = max(num_simulations, 5000)
            return self._calculate_monte_carlo_probability(hole_cards, community_cards, remaining_deck, cards_needed, num_opponents, num_simulations)

    def _calculate_exact_probability(self, hole_cards, community_cards, remaining_deck, cards_needed):
        wins = 0
        ties = 0
        losses = 0
        total = 0

        if cards_needed == 0:
            my_cards = hole_cards + community_cards
            my_hand = self.evaluate_hand(my_cards)

            for opp_card1_idx in range(len(remaining_deck)):
                for opp_card2_idx in range(opp_card1_idx + 1, len(remaining_deck)):
                    opp_hole = [remaining_deck[opp_card1_idx], remaining_deck[opp_card2_idx]]
                    opp_cards = opp_hole + community_cards
                    opp_hand = self.evaluate_hand(opp_cards)

                    total += 1
                    if my_hand > opp_hand:
                        wins += 1
                    elif my_hand == opp_hand:
                        ties += 1
                    else:
                        losses += 1

        elif cards_needed == 1:
            for next_card_idx in range(len(remaining_deck)):
                next_card = remaining_deck[next_card_idx]
                sim_community = community_cards + [next_card]
                my_cards = hole_cards + sim_community
                my_hand = self.evaluate_hand(my_cards)

                for opp_card1_idx in range(len(remaining_deck)):
                    if opp_card1_idx == next_card_idx:
                        continue
                    for opp_card2_idx in range(opp_card1_idx + 1, len(remaining_deck)):
                        if opp_card2_idx == next_card_idx:
                            continue

                        opp_hole = [remaining_deck[opp_card1_idx], remaining_deck[opp_card2_idx]]
                        opp_cards = opp_hole + sim_community
                        opp_hand = self.evaluate_hand(opp_cards)

                        total += 1
                        if my_hand > opp_hand:
                            wins += 1
                        elif my_hand == opp_hand:
                            ties += 1
                        else:
                            losses += 1

        elif cards_needed == 2:
            for card1_idx in range(len(remaining_deck)):
                for card2_idx in range(card1_idx + 1, len(remaining_deck)):
                    next_cards = [remaining_deck[card1_idx], remaining_deck[card2_idx]]
                    sim_community = community_cards + next_cards
                    my_cards = hole_cards + sim_community
                    my_hand = self.evaluate_hand(my_cards)

                    for opp_card1_idx in range(len(remaining_deck)):
                        if opp_card1_idx in [card1_idx, card2_idx]:
                            continue
                        for opp_card2_idx in range(opp_card1_idx + 1, len(remaining_deck)):
                            if opp_card2_idx in [card1_idx, card2_idx]:
                                continue

                            opp_hole = [remaining_deck[opp_card1_idx], remaining_deck[opp_card2_idx]]
                            opp_cards = opp_hole + sim_community
                            opp_hand = self.evaluate_hand(opp_cards)

                            total += 1
                            if my_hand > opp_hand:
                                wins += 1
                            elif my_hand == opp_hand:
                                ties += 1
                            else:
                                losses += 1

        if total == 0:
            return {
                'win_probability': 0.0,
                'tie_probability': 0.0,
                'loss_probability': 0.0,
                'simulations': 0,
                'method': 'exact'
            }

        win_rate = wins / total
        tie_rate = ties / total
        loss_rate = losses / total

        return {
            'win_probability': round(win_rate * 100, 2),
            'tie_probability': round(tie_rate * 100, 2),
            'loss_probability': round(loss_rate * 100, 2),
            'simulations': total,
            'method': 'exact'
        }

    def _calculate_monte_carlo_probability(self, hole_cards, community_cards, remaining_deck, cards_needed, num_opponents, num_simulations):
        wins = 0
        ties = 0
        losses = 0

        import random

        for _ in range(num_simulations):
            sim_deck = remaining_deck.copy()
            random.shuffle(sim_deck)

            sim_community = community_cards + sim_deck[:cards_needed]
            my_cards = hole_cards + sim_community
            my_hand = self.evaluate_hand(my_cards)

            deck_idx = cards_needed
            opponent_wins = False
            opponent_ties = False

            for _ in range(num_opponents):
                opp_hole = sim_deck[deck_idx:deck_idx+2]
                deck_idx += 2
                opp_cards = opp_hole + sim_community
                opp_hand = self.evaluate_hand(opp_cards)

                if opp_hand > my_hand:
                    opponent_wins = True
                    break
                elif opp_hand == my_hand:
                    opponent_ties = True

            if opponent_wins:
                losses += 1
            elif opponent_ties:
                ties += 1
            else:
                wins += 1

        win_rate = wins / num_simulations
        tie_rate = ties / num_simulations
        loss_rate = losses / num_simulations

        return {
            'win_probability': round(win_rate * 100, 2),
            'tie_probability': round(tie_rate * 100, 2),
            'loss_probability': round(loss_rate * 100, 2),
            'simulations': num_simulations,
            'method': 'monte_carlo'
        }

    def get_hand_strength(self, hole_cards, community_cards):
        all_cards = hole_cards + community_cards
        if len(all_cards) < 5:
            return "牌不足"

        hand_rank, _ = self.evaluate_hand(all_cards)
        hand_names = [
            "高牌", "一对", "两对", "三条",
            "顺子", "同花", "葫芦", "四条", "同花顺"
        ]
        return hand_names[hand_rank]

    def calculate_pot_odds(self, pot_size, call_amount):
        if call_amount <= 0:
            return 0
        total_pot = pot_size + call_amount
        pot_odds_ratio = call_amount / total_pot
        return pot_odds_ratio * 100

    def calculate_expected_value(self, win_prob, tie_prob, pot_size, call_amount):
        total_pot = pot_size + call_amount
        win_amount = total_pot
        tie_amount = total_pot / 2

        ev = (win_prob/100 * win_amount) + (tie_prob/100 * tie_amount) - call_amount
        return round(ev, 2)

    def recommend_bet_size(self, win_prob, pot_size, position, street):
        suggestions = []

        if win_prob >= 75:
            bet_size = pot_size * 0.75
            suggestions.append({
                'action': '大注',
                'amount': round(bet_size, 2),
                'reason': '强牌，价值下注'
            })
        elif win_prob >= 60:
            bet_size = pot_size * 0.5
            suggestions.append({
                'action': '中注',
                'amount': round(bet_size, 2),
                'reason': '优势牌，持续施压'
            })
        elif win_prob >= 45:
            bet_size = pot_size * 0.33
            suggestions.append({
                'action': '小注',
                'amount': round(bet_size, 2),
                'reason': '边缘牌，控制底池'
            })

        if win_prob >= 30:
            suggestions.append({
                'action': '过牌',
                'amount': 0,
                'reason': '观察对手反应'
            })

        return suggestions

    def recommend_action(self, win_prob, tie_prob, pot_size, call_amount,
                         current_bet, your_chips, position='middle', street='flop'):
        result = {
            'primary_action': '',
            'reasoning': [],
            'bet_suggestions': [],
            'ev': 0,
            'pot_odds_needed': 0,
            'risk_level': ''
        }

        if call_amount > 0:
            pot_odds = self.calculate_pot_odds(pot_size, call_amount)
            result['pot_odds_needed'] = round(pot_odds, 2)
            ev = self.calculate_expected_value(win_prob, tie_prob, pot_size, call_amount)
            result['ev'] = ev

            if win_prob > pot_odds:
                equity_margin = win_prob - pot_odds
                if equity_margin > 20:
                    result['primary_action'] = '加注'
                    raise_amount = min(call_amount * 3, pot_size * 0.75)
                    result['bet_suggestions'].append({
                        'action': '加注',
                        'amount': round(call_amount + raise_amount, 2),
                        'reason': f'胜率 {win_prob}% 远高于所需 {pot_odds:.1f}%，主动价值'
                    })
                    result['reasoning'].append(f'✓ 期望收益: +{ev}筹码')
                    result['risk_level'] = '低风险'
                elif equity_margin > 5:
                    result['primary_action'] = '跟注'
                    result['bet_suggestions'].append({
                        'action': '跟注',
                        'amount': call_amount,
                        'reason': f'胜率 {win_prob}% 略高于所需 {pot_odds:.1f}%'
                    })
                    result['reasoning'].append(f'✓ 期望收益: +{ev}筹码')
                    result['risk_level'] = '中等风险'
                else:
                    result['primary_action'] = '边缘跟注'
                    result['bet_suggestions'].append({
                        'action': '跟注',
                        'amount': call_amount,
                        'reason': f'胜率 {win_prob}% 接近所需 {pot_odds:.1f}%，边缘情况'
                    })
                    if position == 'late':
                        result['reasoning'].append('✓ 位置优势可以考虑跟注')
                    result['reasoning'].append(f'✓ 期望收益: +{ev}筹码')
                    result['risk_level'] = '高风险'
            else:
                result['primary_action'] = '弃牌'
                result['bet_suggestions'].append({
                    'action': '弃牌',
                    'amount': 0,
                    'reason': f'胜率 {win_prob}% 低于所需 {pot_odds:.1f}%'
                })
                result['reasoning'].append(f'✗ 期望收益: {ev}筹码（负数）')
                result['risk_level'] = '不建议'

                if win_prob > 25 and street in ['flop', 'turn']:
                    outs_estimate = int((win_prob / 100) * 47)
                    result['reasoning'].append(f'你约有 {outs_estimate} 张出牌，但赔率不足')
        else:
            result['primary_action'] = '主动下注'
            suggestions = self.recommend_bet_size(win_prob, pot_size or 100, position, street)
            result['bet_suggestions'] = suggestions

            if win_prob >= 70:
                result['reasoning'].append('✓ 强牌，应该价值下注')
                result['risk_level'] = '低风险'
            elif win_prob >= 50:
                result['reasoning'].append('✓ 优势牌，可以持续下注')
                result['risk_level'] = '中等风险'
            elif win_prob >= 30:
                result['reasoning'].append('→ 边缘牌，谨慎下注或过牌')
                result['risk_level'] = '高风险'
            else:
                result['primary_action'] = '过牌或弃牌'
                result['reasoning'].append('✗ 弱牌，建议过牌')
                result['risk_level'] = '不建议下注'

        if your_chips > 0:
            pot_commitment = (current_bet / your_chips) * 100 if your_chips > 0 else 0
            if pot_commitment > 30:
                result['reasoning'].append(f'⚠ 已投入 {pot_commitment:.1f}% 筹码，注意底池承诺')

        return result