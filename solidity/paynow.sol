// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract MoneyTransfer {
    address public lastPayer;
    address public lastPayee;
    uint256 public lastAmount;

    function transfer_money(address payable payee_input) public payable {
        require(msg.value > 0, "Must send ETH");

        lastPayer = msg.sender;
        lastPayee = payee_input;
        lastAmount = msg.value;

        (bool success, ) = payee_input.call{value: msg.value}("");
        require(success, "Transfer to payee failed");
    }

    function transfer_view() public view returns (address, address, uint256) {
        return (lastPayer, lastPayee, lastAmount);
    }
}