# Campus Coffee Shop Ordering System — Test Plan

**Course:** CSC-154  
**Purpose:** Verify the prototype against the midterm requirements and acceptance criteria.

Start a fresh run of `coffee_shop.py` for each test case unless otherwise specified. Enter each selection separately, pressing Enter after each one. Use the default five-drink menu. Record the observed outcome after completing each case.

## TC-01 — Place a valid customer order (US-01, US-02, US-03)
- **Precondition:** Default menu; no orders.
- **Action:** Choose Customer (1), View drink menu (1), Place an order (2), Coffee (1), enter `Gabriel`, and confirm `y`.
- **Expected result:** Menu lists drinks and prices. Order #1 is confirmed with Gabriel, Coffee, and $2.50. Back out with 0, select Barista (2), and view pending orders (1); order #1 appears as Pending.
- **Actual result / status:** PASS. The system displayed the drink menu and successfully created order #1 for Gabriel, Coffee, and $2.50. The order appeared in the barista's pending orders list.

## TC-02 — Reject invalid choices and cancel (US-02, US-04)
- **Precondition:** Default menu; no orders.
- **Action:** Customer (1), Place an order (2). Enter `99`, then `abc`, then `0`. Place an order again, select Coffee (1), enter a blank name, then `Gabriel`, and confirm `n`. Return to the main menu (0), select Barista (2), and view pending orders (1).
- **Expected result:** Both invalid drink choices display an error and prompt again without crashing; the blank name is rejected. Both cancellations create no order. The pending list reports no pending orders.
- **Actual result / status:** PASS. Invalid drink selections and blank names were rejected. Canceled orders were not created, and the pending orders list remained empty. The program did not crash.

## TC-03 — Complete a pending order and reject invalid IDs (US-05, US-06, US-07)
- **Precondition:** Create order #1 for Gabriel and Coffee as in TC-01, then return to the main menu.
- **Action:** Barista (2), Complete an order (2). Enter `abc`, then `99`, then `1`. View pending orders (1).
- **Expected result:** The first two entries display an error and prompt again with no status change. Order #1 is marked Done; the pending list then reports no pending orders.
- **Actual result / status:** PASS. The system rejected invalid order numbers abc and 99. Order #1 was successfully marked Done and removed from the pending orders list.

## TC-04 — Add a drink and validate its price (US-08, US-10)
- **Precondition:** Default menu.
- **Action:** Manager (3), View drink menu (1), Add a drink (2). Enter `Mocha`; enter `abc`, `-2`, then `4.50` as prices. Return (0), choose Customer (1), view menu (1).
- **Expected result:** Invalid prices are rejected without crashing. Mocha is added as drink #6 at $4.50 and appears in the customer's menu.
- **Actual result / status:** PASS. Invalid prices were rejected, and Mocha was successfully added to the menu for $4.50. The new drink appeared in the customer's menu.

## TC-05 — Remove a drink and block new orders for it (US-09)
- **Precondition:** Default menu.
- **Action:** Manager (3), Remove a drink (3), enter `99`. Choose Remove a drink (3) again and enter `1`. Return (0), Customer (1), view menu (1), then place an order (2), enter `1` and then `0`. Return (0), select Barista (2), and view pending orders (1).
- **Expected result:** Invalid removal is rejected. Coffee is removed, no longer appears in the menu, and selecting its previous number is rejected. The pending list reports no pending orders.
- **Actual result / status:** PASS. The invalid removal selection was rejected. Coffee was successfully removed from the menu, and customers could no longer order it. No pending orders were created.
