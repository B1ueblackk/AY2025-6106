// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract BankSystem {

    address public lastActor;
    uint256 public lastAmount;
    string public lastAction;


    function deposit_money() public payable {
        require(msg.value > 0, "Deposit amount must be greater than 0");
        lastActor = msg.sender;
        lastAmount = msg.value;
        lastAction = "Deposit";
    }


    function withdraw_money(uint256 amount) public {

        require(address(this).balance >= amount, "Insufficient balance in contract");

        (bool success, ) = msg.sender.call{value: amount}("");
        require(success, "Transfer failed.");

        lastActor = msg.sender;
        lastAmount = amount;
        lastAction = "Withdraw";
    }

j
    function getContractBalance() public view returns (uint256) {
        return address(this).balance;
    }
}