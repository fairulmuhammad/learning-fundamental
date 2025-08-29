<?php
use PHPUnit\Framework\TestCase;
use Starter\Calculator;

class CalculatorTest extends TestCase
{
    public function testAdd()
    {
        $this->assertEquals(5, Calculator::add(2, 3));
    }
}
