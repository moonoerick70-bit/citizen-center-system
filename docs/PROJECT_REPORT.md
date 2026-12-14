# CITIZEN SERVICE CENTRE QUEUE AND RECORDS MANAGEMENT SYSTEM
## BoCS2080 – Data Structures and Algorithms
### Group Project Report Template and Technical Report

## 1. Introduction
The Citizen Service Centre Queue and Records Management System is a Python application designed to organise client registration, service requests, waiting queues, referrals, record retrieval and reporting. The system combines the data structures and algorithms covered in Units 1–5 into one integrated application.

## 2. Problem Statement
A service centre may receive many clients requesting different services. Manually recording clients and managing queues can lead to delays, misplaced records, difficulty identifying urgent requests and slow retrieval of historical information. A computerised system can organise these operations and provide consistent records.

## 3. Aim and Objectives
**Aim:** To develop a menu-driven application that manages citizen service requests using appropriate data structures and algorithms.

**Objectives:**
- Register, update and display client records.
- Separate normal and priority requests.
- Serve the highest-priority eligible request first.
- Record completed and cancelled requests and support undo of the latest cancellation.
- Search and sort records using implemented algorithms.
- Represent service categories as a tree and referrals as a graph.
- Save and reload records using persistent files.

## 4. Scope, Users and Constraints
**Users:** Reception staff, service-desk staff and a system operator.

**Inputs:** Client ID, full name, mobile number, service category, priority and assigned desk.

**Outputs:** Client listings, queue listings, service outcomes, referral paths and sorted reports.

**Assumptions:** Each client ID is unique. Priority values are urgent, appointment or normal. A pending request is eligible for serving or cancellation.

**Constraints:** The application is a local command-line prototype. It does not provide user authentication, network access, concurrent multi-user editing or live SMS notifications.

## 5. System Design
The program uses a modular design. `main.py` handles interaction; `system_manager.py` integrates the data structures and business rules; individual modules implement each required structure or algorithm; `file_manager.py` handles persistence.

### Main process pseudocode
```
START
LOAD saved client records
IF no records exist
    CREATE sample records
    SAVE records
END IF
REPEAT
    DISPLAY menu
    READ user choice
    VALIDATE choice
    EXECUTE selected operation
UNTIL user chooses exit
SAVE all records
STOP
```

### Register client pseudocode
```
READ client ID, name, mobile, service and priority
IF client ID already exists
    DISPLAY duplicate ID error
ELSE IF required fields are empty
    DISPLAY validation error
ELSE
    CREATE client record
    ADD record to dynamic array and linked list
    ADD record to BST and hash table
    IF priority is urgent or appointment
        INSERT into priority heap
    ELSE
        ENQUEUE into normal FIFO queue
    END IF
END IF
```

### Serve next client pseudocode
```
IF priority heap is not empty
    REMOVE highest-priority client
ELSE IF normal queue is not empty
    DEQUEUE front client
ELSE
    DISPLAY no clients waiting
END IF
IF a client was selected
    CHANGE status to completed
    RECORD completion time
END IF
```

## 6. Data Structures and Algorithms
| Requirement | Implementation | Purpose |
|---|---|---|
| Dynamic array | `dynamic_array.py` | Resizable client-record storage |
| Linked list | `linked_list.py` | Insert, delete, search, update and traversal |
| FIFO queue | `queue.py` | Normal requests |
| Stack | `stack.py` | Undo most recent cancellation |
| Heap | `priority_queue.py` | Select highest-priority request |
| Tree | `service_tree.py` | Service category hierarchy |
| Graph | `referral_graph.py` | Department referrals using BFS/DFS |
| BST | `bst.py` | Client-ID retrieval |
| Hash table | `hash_table.py` | Average-case Client-ID lookup |
| Searching | `search_algorithms.py` | Linear and binary search |
| Sorting | `sorting_algorithms.py` | Bubble, merge and quick sort |
| File index | `file_manager.py` | Client-ID to JSON-record position |

## 7. Complexity Analysis
Let n be the number of records, h the height of a BST, and V and E the vertices and edges in the referral graph.

| Operation | Expected/theoretical time | Explanation |
|---|---:|---|
| Dynamic-array access | O(1) | Direct index access |
| Dynamic-array append | O(1) amortised; O(n) resize | Occasional capacity expansion |
| Linked-list search | O(n) | May inspect every node |
| Normal queue enqueue/dequeue | O(1) | Rear/front pointer operations |
| Stack push/pop | O(1) | End insertion/removal |
| Heap insert/remove | O(log n) | Restore heap order |
| Hash lookup | O(1) average; O(n) worst | Depends on collisions |
| BST search/insert/delete | O(log n) average; O(n) worst | Depends on tree balance |
| Linear search | O(n) | Sequential scan |
| Binary search | O(log n) | Requires sorted records |
| Bubble sort | O(n²) | Nested comparisons |
| Merge sort | O(n log n) | Divide and merge |
| Quick sort | O(n log n) average; O(n²) worst | Partitioning |
| BFS/DFS | O(V + E) | Each vertex/edge visited at most a constant number of times |

Observed timings should be measured on the group's actual computers and reported separately from theoretical complexity.

## 8. File Organisation and Persistence
The system saves records in JSON and CSV formats. At startup it reloads JSON records. A separate JSON index maps Client IDs to positions in the saved record array. Sequential organisation scans records in order; direct/hashed organisation computes a bucket from a key; indexed organisation consults an index before accessing a record. B-tree/B+ tree indexes are suitable for larger disk-based datasets because they reduce the number of disk pages that must be accessed. External sorting divides a large dataset into manageable sorted runs and merges those runs.

## 9. Testing
Run `python -m unittest discover -s tests -v`. The included tests check sample-data count, hash/BST retrieval, priority service order, cancellation/undo, sorting algorithms and save/load.

Add manual test evidence after running the program:
| Test | Input/action | Expected result | Actual result |
|---|---|---|---|
| Register | New unique ID and valid details | Client appears in records and correct queue | Complete after execution |
| Duplicate ID | Reuse existing ID | Duplicate ID rejected | Complete after execution |
| Serve priority | Have urgent and normal requests waiting | Urgent request served first | Complete after execution |
| Cancel/undo | Cancel pending request, then undo | Status returns to pending and request is requeued | Complete after execution |
| Search | Search existing and missing IDs | Correct record / not found | Complete after execution |
| Persistence | Save, close and restart | Saved records reload | Complete after execution |

## 10. Limitations and Future Improvements
The prototype does not implement authentication, a graphical interface, simultaneous access, audit logging or automatic queue-time estimates. Future versions could add role-based access, database storage, a GUI/web interface, stronger validation, backups and multi-user concurrency controls.

## 11. Conclusion
The project integrates the major data structures and algorithms from Units 1–5 into a practical service-centre scenario. It demonstrates how the choice of data structure affects insertion, retrieval, ordering, cancellation, reporting and persistence.

## 12. Group Contribution Log
Complete this section truthfully with your actual group members and work:
| Member | Actual contribution | Evidence |
|---|---|---|
| Student 1 | To be completed by group | Commit/history or module explanation |
| Student 2 | To be completed by group | Commit/history or module explanation |
| Student 3 | To be completed by group | Commit/history or module explanation |
