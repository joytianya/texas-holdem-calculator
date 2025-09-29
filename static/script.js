const SUITS = ['♠', '♥', '♦', '♣'];
const RANKS = ['A', 'K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2'];
let currentCardInput = null;
let selectedCards = new Set();
let currentFilterSuit = 'all';

// Position layouts for different player counts
const POSITION_LAYOUTS = {
    2: [
        { name: 'SB', desc: '小盲注', category: 'blinds', className: 'small-blind' },
        { name: 'BB', desc: '大盲注', category: 'blinds', className: 'big-blind' }
    ],
    3: [
        { name: 'BTN', desc: '庄家', category: 'late', className: 'button' },
        { name: 'SB', desc: '小盲注', category: 'blinds', className: 'small-blind' },
        { name: 'BB', desc: '大盲注', category: 'blinds', className: 'big-blind' }
    ],
    4: [
        { name: 'UTG', desc: '枪口位', category: 'early', className: '' },
        { name: 'BTN', desc: '庄家', category: 'late', className: 'button' },
        { name: 'SB', desc: '小盲注', category: 'blinds', className: 'small-blind' },
        { name: 'BB', desc: '大盲注', category: 'blinds', className: 'big-blind' }
    ],
    5: [
        { name: 'UTG', desc: '枪口位', category: 'early', className: '' },
        { name: 'CO', desc: '关煞位', category: 'late', className: '' },
        { name: 'BTN', desc: '庄家', category: 'late', className: 'button' },
        { name: 'SB', desc: '小盲注', category: 'blinds', className: 'small-blind' },
        { name: 'BB', desc: '大盲注', category: 'blinds', className: 'big-blind' }
    ],
    6: [
        { name: 'UTG', desc: '枪口位', category: 'early', className: '' },
        { name: 'MP', desc: '中位', category: 'middle', className: '' },
        { name: 'CO', desc: '关煞位', category: 'late', className: '' },
        { name: 'BTN', desc: '庄家', category: 'late', className: 'button' },
        { name: 'SB', desc: '小盲注', category: 'blinds', className: 'small-blind' },
        { name: 'BB', desc: '大盲注', category: 'blinds', className: 'big-blind' }
    ],
    7: [
        { name: 'UTG', desc: '枪口位', category: 'early', className: '' },
        { name: 'MP', desc: '中位1', category: 'middle', className: '' },
        { name: 'MP+1', desc: '中位2', category: 'middle', className: '' },
        { name: 'CO', desc: '关煞位', category: 'late', className: '' },
        { name: 'BTN', desc: '庄家', category: 'late', className: 'button' },
        { name: 'SB', desc: '小盲注', category: 'blinds', className: 'small-blind' },
        { name: 'BB', desc: '大盲注', category: 'blinds', className: 'big-blind' }
    ],
    8: [
        { name: 'UTG', desc: '枪口位', category: 'early', className: '' },
        { name: 'UTG+1', desc: '前位2', category: 'early', className: '' },
        { name: 'MP', desc: '中位1', category: 'middle', className: '' },
        { name: 'MP+1', desc: '中位2', category: 'middle', className: '' },
        { name: 'CO', desc: '关煞位', category: 'late', className: '' },
        { name: 'BTN', desc: '庄家', category: 'late', className: 'button' },
        { name: 'SB', desc: '小盲注', category: 'blinds', className: 'small-blind' },
        { name: 'BB', desc: '大盲注', category: 'blinds', className: 'big-blind' }
    ],
    9: [
        { name: 'UTG', desc: '枪口位', category: 'early', className: '' },
        { name: 'UTG+1', desc: '前位2', category: 'early', className: '' },
        { name: 'MP', desc: '中位1', category: 'middle', className: '' },
        { name: 'MP+1', desc: '中位2', category: 'middle', className: '' },
        { name: 'MP+2', desc: '中位3', category: 'middle', className: '' },
        { name: 'CO', desc: '关煞位', category: 'late', className: '' },
        { name: 'BTN', desc: '庄家', category: 'late', className: 'button' },
        { name: 'SB', desc: '小盲注', category: 'blinds', className: 'small-blind' },
        { name: 'BB', desc: '大盲注', category: 'blinds', className: 'big-blind' }
    ]
};

function initCardPicker() {
    const grid = document.getElementById('card-picker-grid');
    grid.innerHTML = '';

    RANKS.forEach(rank => {
        SUITS.forEach(suit => {
            const card = rank + suit;
            if (currentFilterSuit === 'all' || currentFilterSuit === suit) {
                const cardDiv = document.createElement('div');
                cardDiv.className = 'card-option';
                cardDiv.classList.add((suit === '♥' || suit === '♦') ? 'red' : 'black');

                if (selectedCards.has(card)) {
                    cardDiv.classList.add('used');
                }

                cardDiv.textContent = card;
                cardDiv.onclick = () => selectCard(card);
                grid.appendChild(cardDiv);
            }
        });
    });
}

function openCardPicker(inputId) {
    currentCardInput = inputId;
    const modal = document.getElementById('card-picker-modal');
    modal.classList.remove('hidden');
    currentFilterSuit = 'all';
    updateSelectedCards();
    initCardPicker();
}

function closeCardPicker() {
    const modal = document.getElementById('card-picker-modal');
    modal.classList.add('hidden');
    currentCardInput = null;
}

function selectCard(card) {
    if (selectedCards.has(card)) {
        return;
    }

    const input = document.getElementById(currentCardInput);
    const display = document.getElementById(currentCardInput + '-display');

    const oldCard = input.value;
    if (oldCard) {
        selectedCards.delete(oldCard);
    }

    input.value = card;
    selectedCards.add(card);

    display.innerHTML = `<span>${card}</span>`;
    display.classList.add('filled');
    display.classList.add((card.includes('♥') || card.includes('♦')) ? 'red' : 'black');

    closeCardPicker();
}

function clearSelectedCard() {
    if (!currentCardInput) return;

    const input = document.getElementById(currentCardInput);
    const display = document.getElementById(currentCardInput + '-display');

    const oldCard = input.value;
    if (oldCard) {
        selectedCards.delete(oldCard);
    }

    input.value = '';
    display.innerHTML = '<span class="card-placeholder">点击选择</span>';
    display.className = 'card-slot' + (currentCardInput.startsWith('comm') ? ' small' : '');

    closeCardPicker();
}

function filterSuit(suit) {
    currentFilterSuit = suit;

    document.querySelectorAll('.suit-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');

    initCardPicker();
}

function updateSelectedCards() {
    selectedCards.clear();
    ['hole1', 'hole2', 'comm1', 'comm2', 'comm3', 'comm4', 'comm5'].forEach(id => {
        const value = document.getElementById(id).value;
        if (value) {
            selectedCards.add(value);
        }
    });
}

document.getElementById('calculate-btn').addEventListener('click', async () => {
    const hole1 = document.getElementById('hole1').value.trim();
    const hole2 = document.getElementById('hole2').value.trim();

    const comm1 = document.getElementById('comm1').value.trim();
    const comm2 = document.getElementById('comm2').value.trim();
    const comm3 = document.getElementById('comm3').value.trim();
    const comm4 = document.getElementById('comm4').value.trim();
    const comm5 = document.getElementById('comm5').value.trim();

    const numOpponents = document.getElementById('opponents').value;
    const potSize = document.getElementById('pot_size').value;
    const callAmount = document.getElementById('call_amount').value;
    const currentBet = document.getElementById('current_bet').value;
    const yourChips = document.getElementById('your_chips').value;
    const position = document.getElementById('position').value;
    const street = document.getElementById('street').value;

    const holeCards = [hole1, hole2].filter(c => c);
    const communityCards = [comm1, comm2, comm3, comm4, comm5].filter(c => c);

    const errorDiv = document.getElementById('error');
    const resultsDiv = document.getElementById('results');

    errorDiv.classList.add('hidden');
    resultsDiv.classList.add('hidden');

    if (holeCards.length !== 2) {
        showError('请选择2张手牌');
        return;
    }

    try {
        const response = await fetch('/calculate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                hole_cards: holeCards,
                community_cards: communityCards,
                num_opponents: parseInt(numOpponents),
                pot_size: parseFloat(potSize),
                call_amount: parseFloat(callAmount),
                current_bet: parseFloat(currentBet),
                your_chips: parseFloat(yourChips),
                position: position,
                street: street
            })
        });

        const data = await response.json();

        if (!response.ok) {
            showError(data.error || '计算出错');
            return;
        }

        document.getElementById('hand-strength').textContent = data.hand_strength;
        document.getElementById('win-prob').textContent = data.win_probability + '%';
        document.getElementById('tie-prob').textContent = data.tie_probability + '%';
        document.getElementById('loss-prob').textContent = data.loss_probability + '%';

        const methodLabel = document.getElementById('calc-method');
        if (data.method === 'exact') {
            methodLabel.textContent = `✓ 精确计算 (${data.simulations}种组合)`;
            methodLabel.style.background = '#10b981';
        } else {
            methodLabel.textContent = `≈ 模拟计算 (${data.simulations}次)`;
            methodLabel.style.background = '#667eea';
        }

        document.getElementById('primary-action').textContent = data.primary_action;
        document.getElementById('risk-level').textContent = data.risk_level;

        const evValue = document.getElementById('ev-value');
        if (data.expected_value !== 0) {
            evValue.textContent = (data.expected_value > 0 ? '+' : '') + data.expected_value + ' 筹码';
            evValue.style.color = data.expected_value > 0 ? '#10b981' : '#ef4444';
            document.getElementById('pot-odds').textContent = data.pot_odds_needed + '%';
            document.getElementById('ev-section').style.display = 'flex';
        } else {
            document.getElementById('ev-section').style.display = 'none';
        }

        const betContainer = document.getElementById('bet-suggestions-container');
        betContainer.innerHTML = '';
        if (data.bet_suggestions && data.bet_suggestions.length > 0) {
            data.bet_suggestions.forEach(suggestion => {
                const suggestionDiv = document.createElement('div');
                suggestionDiv.className = 'bet-suggestion';
                suggestionDiv.innerHTML = `
                    <div class="bet-action">${suggestion.action}</div>
                    <div class="bet-amount">${suggestion.amount > 0 ? suggestion.amount + ' 筹码' : '无需下注'}</div>
                    <div class="bet-reason">${suggestion.reason}</div>
                `;
                betContainer.appendChild(suggestionDiv);
            });
            document.getElementById('bet-suggestions-section').style.display = 'block';
        } else {
            document.getElementById('bet-suggestions-section').style.display = 'none';
        }

        const reasoningList = document.getElementById('reasoning-list');
        reasoningList.innerHTML = '';
        if (data.reasoning && data.reasoning.length > 0) {
            data.reasoning.forEach(reason => {
                const li = document.createElement('li');
                li.textContent = reason;
                reasoningList.appendChild(li);
            });
        }

        resultsDiv.classList.remove('hidden');
        resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });

    } catch (error) {
        showError('网络错误: ' + error.message);
    }
});

function showError(message) {
    const errorDiv = document.getElementById('error');
    errorDiv.textContent = message;
    errorDiv.classList.remove('hidden');
    errorDiv.scrollIntoView({ behavior: 'smooth' });
}

document.getElementById('card-picker-modal').addEventListener('click', (e) => {
    if (e.target.id === 'card-picker-modal') {
        closeCardPicker();
    }
});

function toggleHelp() {
    const helpPanel = document.getElementById('help-panel');
    helpPanel.classList.toggle('hidden');
}

// Position layout functions
function updatePositionLayout() {
    const opponents = parseInt(document.getElementById('opponents').value);
    const totalPlayers = opponents + 1; // +1 for user
    const layout = POSITION_LAYOUTS[totalPlayers];
    const layoutContainer = document.getElementById('position-layout');

    if (!layout) {
        layoutContainer.innerHTML = '<p style="color: var(--gray-400); text-align: center;">请选择2-9个对手</p>';
        return;
    }

    layoutContainer.innerHTML = '';

    layout.forEach((position, index) => {
        const seatDiv = document.createElement('div');
        seatDiv.className = `position-seat ${position.className}`;
        seatDiv.dataset.index = index;
        seatDiv.dataset.category = position.category;

        seatDiv.innerHTML = `
            <div class="position-order-indicator">${index + 1}</div>
            <div class="position-name">${position.name}</div>
            <div class="position-desc">${position.desc}</div>
        `;

        seatDiv.onclick = () => selectPosition(index, position.category);
        layoutContainer.appendChild(seatDiv);
    });

    // Auto-select middle position by default
    const defaultIndex = Math.floor(layout.length / 2);
    selectPosition(defaultIndex, layout[defaultIndex].category);
}

function selectPosition(index, category) {
    // Remove previous selection
    document.querySelectorAll('.position-seat').forEach(seat => {
        seat.classList.remove('selected');
    });

    // Select new position
    const selectedSeat = document.querySelector(`[data-index="${index}"]`);
    if (selectedSeat) {
        selectedSeat.classList.add('selected');
    }

    // Update hidden inputs
    document.getElementById('position').value = category;
    document.getElementById('selected-position-index').value = index;
}

// Initialize position layout on page load
document.addEventListener('DOMContentLoaded', function() {
    updatePositionLayout();

    // Listen for opponent count changes
    document.getElementById('opponents').addEventListener('input', updatePositionLayout);
});

updateSelectedCards();